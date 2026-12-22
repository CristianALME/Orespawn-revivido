package com.mcemerald53.orespawnrebornjava;

import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.valueproviders.UniformInt;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ArmorMaterial;
import net.minecraft.world.item.AxeItem;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.HoeItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.PickaxeItem;
import net.minecraft.world.item.ShovelItem;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.crafting.Ingredient;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.DropExperienceBlock;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.common.SimpleTier;
import net.neoforged.neoforge.registries.DeferredBlock;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

/**
 * OreSpawn Reborn Java - Fase 1.
 *
 * Reconstruccion por fases de la experiencia de minerales y equipo del
 * OreSpawn clasico, escrita desde cero con codigo y texturas propios.
 * Esta fase solo incluye la base: menas, materiales, bloques de
 * almacenamiento, herramientas, armaduras, recetas y generacion natural.
 */
@Mod(OreSpawnRebornJava.MODID)
public class OreSpawnRebornJava {
    public static final String MODID = "orespawn_reborn_java";

    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
    public static final DeferredRegister<ArmorMaterial> ARMOR_MATERIALS =
            DeferredRegister.create(Registries.ARMOR_MATERIAL, MODID);
    public static final DeferredRegister<CreativeModeTab> CREATIVE_TABS =
            DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MODID);

    // ------------------------------------------------------------------
    // Menas (con variante de pizarra profunda)
    // ------------------------------------------------------------------
    public static final DeferredBlock<Block> AMETHYST_ORE = registerOre("amethyst_ore", 3, 7, 3.5F, 6.0F, MapColor.COLOR_PURPLE, SoundType.STONE);
    public static final DeferredBlock<Block> DEEPSLATE_AMETHYST_ORE = registerOre("deepslate_amethyst_ore", 3, 7, 4.5F, 6.0F, MapColor.COLOR_PURPLE, SoundType.DEEPSLATE);
    public static final DeferredBlock<Block> RUBY_ORE = registerOre("ruby_ore", 5, 10, 4.5F, 9.0F, MapColor.COLOR_RED, SoundType.STONE);
    public static final DeferredBlock<Block> DEEPSLATE_RUBY_ORE = registerOre("deepslate_ruby_ore", 5, 10, 5.5F, 9.0F, MapColor.COLOR_RED, SoundType.DEEPSLATE);
    public static final DeferredBlock<Block> TITANIUM_ORE = registerOre("titanium_ore", 2, 5, 4.0F, 8.0F, MapColor.COLOR_LIGHT_GRAY, SoundType.STONE);
    public static final DeferredBlock<Block> DEEPSLATE_TITANIUM_ORE = registerOre("deepslate_titanium_ore", 2, 5, 5.0F, 8.0F, MapColor.COLOR_LIGHT_GRAY, SoundType.DEEPSLATE);
    public static final DeferredBlock<Block> URANIUM_ORE = registerOre("uranium_ore", 2, 5, 4.0F, 8.0F, MapColor.COLOR_YELLOW, SoundType.STONE);
    public static final DeferredBlock<Block> DEEPSLATE_URANIUM_ORE = registerOre("deepslate_uranium_ore", 2, 5, 5.0F, 8.0F, MapColor.COLOR_YELLOW, SoundType.DEEPSLATE);
    public static final DeferredBlock<Block> SALT_ORE = registerOre("salt_ore", 0, 2, 2.0F, 3.0F, MapColor.SNOW, SoundType.STONE);
    public static final DeferredBlock<Block> DEEPSLATE_SALT_ORE = registerOre("deepslate_salt_ore", 0, 2, 3.0F, 3.0F, MapColor.SNOW, SoundType.DEEPSLATE);

    // ------------------------------------------------------------------
    // Bloques de almacenamiento
    // ------------------------------------------------------------------
    public static final DeferredBlock<Block> AMETHYST_BLOCK = registerStorageBlock("amethyst_block", 4.0F, 7.0F, MapColor.COLOR_PURPLE, SoundType.AMETHYST);
    public static final DeferredBlock<Block> RUBY_BLOCK = registerStorageBlock("ruby_block", 4.0F, 7.0F, MapColor.COLOR_RED, SoundType.AMETHYST);
    public static final DeferredBlock<Block> TITANIUM_BLOCK = registerStorageBlock("titanium_block", 5.0F, 10.0F, MapColor.COLOR_LIGHT_GRAY, SoundType.METAL);
    public static final DeferredBlock<Block> URANIUM_BLOCK = registerStorageBlock("uranium_block", 5.0F, 10.0F, MapColor.COLOR_YELLOW, SoundType.METAL);
    public static final DeferredBlock<Block> SALT_BLOCK = registerStorageBlock("salt_block", 1.5F, 2.0F, MapColor.SNOW, SoundType.STONE);
    public static final DeferredBlock<Block> ULTIMATE_BLOCK = registerStorageBlock("ultimate_block", 6.0F, 12.0F, MapColor.COLOR_CYAN, SoundType.METAL);

    // ------------------------------------------------------------------
    // Materiales
    // ------------------------------------------------------------------
    public static final DeferredItem<Item> AMETHYST = ITEMS.registerSimpleItem("amethyst");
    public static final DeferredItem<Item> RUBY = ITEMS.registerSimpleItem("ruby");
    public static final DeferredItem<Item> TITANIUM_NUGGET = ITEMS.registerSimpleItem("titanium_nugget");
    public static final DeferredItem<Item> TITANIUM_INGOT = ITEMS.registerSimpleItem("titanium_ingot");
    public static final DeferredItem<Item> URANIUM_NUGGET = ITEMS.registerSimpleItem("uranium_nugget");
    public static final DeferredItem<Item> URANIUM_INGOT = ITEMS.registerSimpleItem("uranium_ingot");
    public static final DeferredItem<Item> SALT = ITEMS.registerSimpleItem("salt");
    public static final DeferredItem<Item> ULTIMATE_INGOT = ITEMS.registerSimpleItem("ultimate_ingot");

    // ------------------------------------------------------------------
    // Niveles de herramienta (valores propios, sensacion poderosa)
    // ------------------------------------------------------------------
    public static final Tier AMETHYST_TIER = new SimpleTier(
            BlockTags.INCORRECT_FOR_DIAMOND_TOOL, 2200, 9.5F, 4.5F, 18,
            () -> Ingredient.of(AMETHYST.get()));
    public static final Tier EMERALD_TIER = new SimpleTier(
            BlockTags.INCORRECT_FOR_DIAMOND_TOOL, 2600, 10.5F, 5.5F, 20,
            () -> Ingredient.of(Items.EMERALD));
    public static final Tier RUBY_TIER = new SimpleTier(
            BlockTags.INCORRECT_FOR_NETHERITE_TOOL, 3200, 12.0F, 7.0F, 22,
            () -> Ingredient.of(RUBY.get()));
    public static final Tier ULTIMATE_TIER = new SimpleTier(
            BlockTags.INCORRECT_FOR_NETHERITE_TOOL, 6000, 16.0F, 10.0F, 28,
            () -> Ingredient.of(ULTIMATE_INGOT.get()));

    // ------------------------------------------------------------------
    // Herramientas: amatista, esmeralda, rubi y ultimate
    // ------------------------------------------------------------------
    public static final DeferredItem<SwordItem> AMETHYST_SWORD = registerSword("amethyst_sword", AMETHYST_TIER, 3.0F, -2.4F);
    public static final DeferredItem<PickaxeItem> AMETHYST_PICKAXE = registerPickaxe("amethyst_pickaxe", AMETHYST_TIER, 1.0F, -2.8F);
    public static final DeferredItem<AxeItem> AMETHYST_AXE = registerAxe("amethyst_axe", AMETHYST_TIER, 5.0F, -3.0F);
    public static final DeferredItem<ShovelItem> AMETHYST_SHOVEL = registerShovel("amethyst_shovel", AMETHYST_TIER, 1.5F, -3.0F);
    public static final DeferredItem<HoeItem> AMETHYST_HOE = registerHoe("amethyst_hoe", AMETHYST_TIER, -2.0F, 0.5F);

    public static final DeferredItem<SwordItem> EMERALD_SWORD = registerSword("emerald_sword", EMERALD_TIER, 3.0F, -2.4F);
    public static final DeferredItem<PickaxeItem> EMERALD_PICKAXE = registerPickaxe("emerald_pickaxe", EMERALD_TIER, 1.0F, -2.8F);
    public static final DeferredItem<AxeItem> EMERALD_AXE = registerAxe("emerald_axe", EMERALD_TIER, 6.0F, -2.9F);
    public static final DeferredItem<ShovelItem> EMERALD_SHOVEL = registerShovel("emerald_shovel", EMERALD_TIER, 1.5F, -3.0F);
    public static final DeferredItem<HoeItem> EMERALD_HOE = registerHoe("emerald_hoe", EMERALD_TIER, -2.0F, 1.0F);

    public static final DeferredItem<SwordItem> RUBY_SWORD = registerSword("ruby_sword", RUBY_TIER, 4.0F, -2.3F);
    public static final DeferredItem<PickaxeItem> RUBY_PICKAXE = registerPickaxe("ruby_pickaxe", RUBY_TIER, 2.0F, -2.7F);
    public static final DeferredItem<AxeItem> RUBY_AXE = registerAxe("ruby_axe", RUBY_TIER, 7.0F, -2.8F);
    public static final DeferredItem<ShovelItem> RUBY_SHOVEL = registerShovel("ruby_shovel", RUBY_TIER, 2.0F, -2.9F);
    public static final DeferredItem<HoeItem> RUBY_HOE = registerHoe("ruby_hoe", RUBY_TIER, -1.0F, 1.5F);

    public static final DeferredItem<SwordItem> ULTIMATE_SWORD = registerSword("ultimate_sword", ULTIMATE_TIER, 6.0F, -2.2F);
    public static final DeferredItem<PickaxeItem> ULTIMATE_PICKAXE = registerPickaxe("ultimate_pickaxe", ULTIMATE_TIER, 3.0F, -2.6F);
    public static final DeferredItem<AxeItem> ULTIMATE_AXE = registerAxe("ultimate_axe", ULTIMATE_TIER, 9.0F, -2.6F);
    public static final DeferredItem<ShovelItem> ULTIMATE_SHOVEL = registerShovel("ultimate_shovel", ULTIMATE_TIER, 3.0F, -2.8F);
    public static final DeferredItem<HoeItem> ULTIMATE_HOE = registerHoe("ultimate_hoe", ULTIMATE_TIER, 0.0F, 2.0F);

    // ------------------------------------------------------------------
    // Materiales de armadura
    // ------------------------------------------------------------------
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> AMETHYST_ARMOR_MATERIAL =
            registerArmorMaterial("amethyst", 3, 8, 7, 4, 18, 2.0F, 0.0F, () -> Ingredient.of(AMETHYST.get()));
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> EMERALD_ARMOR_MATERIAL =
            registerArmorMaterial("emerald", 4, 9, 7, 4, 20, 2.5F, 0.0F, () -> Ingredient.of(Items.EMERALD));
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> RUBY_ARMOR_MATERIAL =
            registerArmorMaterial("ruby", 4, 10, 8, 4, 22, 3.0F, 0.05F, () -> Ingredient.of(RUBY.get()));
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> ULTIMATE_ARMOR_MATERIAL =
            registerArmorMaterial("ultimate", 5, 11, 9, 5, 28, 4.0F, 0.1F, () -> Ingredient.of(ULTIMATE_INGOT.get()));

    // ------------------------------------------------------------------
    // Armaduras
    // ------------------------------------------------------------------
    public static final DeferredItem<ArmorItem> AMETHYST_HELMET = registerArmor("amethyst_helmet", AMETHYST_ARMOR_MATERIAL, ArmorItem.Type.HELMET, 40);
    public static final DeferredItem<ArmorItem> AMETHYST_CHESTPLATE = registerArmor("amethyst_chestplate", AMETHYST_ARMOR_MATERIAL, ArmorItem.Type.CHESTPLATE, 40);
    public static final DeferredItem<ArmorItem> AMETHYST_LEGGINGS = registerArmor("amethyst_leggings", AMETHYST_ARMOR_MATERIAL, ArmorItem.Type.LEGGINGS, 40);
    public static final DeferredItem<ArmorItem> AMETHYST_BOOTS = registerArmor("amethyst_boots", AMETHYST_ARMOR_MATERIAL, ArmorItem.Type.BOOTS, 40);

    public static final DeferredItem<ArmorItem> EMERALD_HELMET = registerArmor("emerald_helmet", EMERALD_ARMOR_MATERIAL, ArmorItem.Type.HELMET, 45);
    public static final DeferredItem<ArmorItem> EMERALD_CHESTPLATE = registerArmor("emerald_chestplate", EMERALD_ARMOR_MATERIAL, ArmorItem.Type.CHESTPLATE, 45);
    public static final DeferredItem<ArmorItem> EMERALD_LEGGINGS = registerArmor("emerald_leggings", EMERALD_ARMOR_MATERIAL, ArmorItem.Type.LEGGINGS, 45);
    public static final DeferredItem<ArmorItem> EMERALD_BOOTS = registerArmor("emerald_boots", EMERALD_ARMOR_MATERIAL, ArmorItem.Type.BOOTS, 45);

    public static final DeferredItem<ArmorItem> RUBY_HELMET = registerArmor("ruby_helmet", RUBY_ARMOR_MATERIAL, ArmorItem.Type.HELMET, 55);
    public static final DeferredItem<ArmorItem> RUBY_CHESTPLATE = registerArmor("ruby_chestplate", RUBY_ARMOR_MATERIAL, ArmorItem.Type.CHESTPLATE, 55);
    public static final DeferredItem<ArmorItem> RUBY_LEGGINGS = registerArmor("ruby_leggings", RUBY_ARMOR_MATERIAL, ArmorItem.Type.LEGGINGS, 55);
    public static final DeferredItem<ArmorItem> RUBY_BOOTS = registerArmor("ruby_boots", RUBY_ARMOR_MATERIAL, ArmorItem.Type.BOOTS, 55);

    public static final DeferredItem<ArmorItem> ULTIMATE_HELMET = registerArmor("ultimate_helmet", ULTIMATE_ARMOR_MATERIAL, ArmorItem.Type.HELMET, 90);
    public static final DeferredItem<ArmorItem> ULTIMATE_CHESTPLATE = registerArmor("ultimate_chestplate", ULTIMATE_ARMOR_MATERIAL, ArmorItem.Type.CHESTPLATE, 90);
    public static final DeferredItem<ArmorItem> ULTIMATE_LEGGINGS = registerArmor("ultimate_leggings", ULTIMATE_ARMOR_MATERIAL, ArmorItem.Type.LEGGINGS, 90);
    public static final DeferredItem<ArmorItem> ULTIMATE_BOOTS = registerArmor("ultimate_boots", ULTIMATE_ARMOR_MATERIAL, ArmorItem.Type.BOOTS, 90);

    // ------------------------------------------------------------------
    // Pestana creativa con todo el contenido de la fase 1
    // ------------------------------------------------------------------
    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> PHASE1_TAB =
            CREATIVE_TABS.register("phase1", () -> CreativeModeTab.builder()
                    .title(Component.translatable("itemGroup." + MODID + ".phase1"))
                    .icon(() -> new ItemStack(RUBY.get()))
                    .displayItems((parameters, output) -> ITEMS.getEntries()
                            .forEach(entry -> output.accept(entry.get())))
                    .build());

    public OreSpawnRebornJava(IEventBus modEventBus) {
        BLOCKS.register(modEventBus);
        ITEMS.register(modEventBus);
        ARMOR_MATERIALS.register(modEventBus);
        CREATIVE_TABS.register(modEventBus);
    }

    // ------------------------------------------------------------------
    // Ayudantes de registro
    // ------------------------------------------------------------------
    private static DeferredBlock<Block> registerOre(String name, int xpMin, int xpMax,
                                                    float hardness, float resistance,
                                                    MapColor color, SoundType sound) {
        DeferredBlock<Block> block = BLOCKS.register(name, () -> new DropExperienceBlock(
                UniformInt.of(xpMin, xpMax),
                BlockBehaviour.Properties.of()
                        .mapColor(color)
                        .strength(hardness, resistance)
                        .requiresCorrectToolForDrops()
                        .sound(sound)));
        ITEMS.registerSimpleBlockItem(block);
        return block;
    }

    private static DeferredBlock<Block> registerStorageBlock(String name, float hardness, float resistance,
                                                              MapColor color, SoundType sound) {
        DeferredBlock<Block> block = BLOCKS.register(name, () -> new Block(
                BlockBehaviour.Properties.of()
                        .mapColor(color)
                        .strength(hardness, resistance)
                        .requiresCorrectToolForDrops()
                        .sound(sound)));
        ITEMS.registerSimpleBlockItem(block);
        return block;
    }

    private static DeferredItem<SwordItem> registerSword(String name, Tier tier, float damage, float speed) {
        return ITEMS.register(name, () -> new SwordItem(tier,
                new Item.Properties().attributes(SwordItem.createAttributes(tier, damage, speed))));
    }

    private static DeferredItem<PickaxeItem> registerPickaxe(String name, Tier tier, float damage, float speed) {
        return ITEMS.register(name, () -> new PickaxeItem(tier,
                new Item.Properties().attributes(PickaxeItem.createAttributes(tier, damage, speed))));
    }

    private static DeferredItem<AxeItem> registerAxe(String name, Tier tier, float damage, float speed) {
        return ITEMS.register(name, () -> new AxeItem(tier,
                new Item.Properties().attributes(AxeItem.createAttributes(tier, damage, speed))));
    }

    private static DeferredItem<ShovelItem> registerShovel(String name, Tier tier, float damage, float speed) {
        return ITEMS.register(name, () -> new ShovelItem(tier,
                new Item.Properties().attributes(ShovelItem.createAttributes(tier, damage, speed))));
    }

    private static DeferredItem<HoeItem> registerHoe(String name, Tier tier, float damage, float speed) {
        return ITEMS.register(name, () -> new HoeItem(tier,
                new Item.Properties().attributes(HoeItem.createAttributes(tier, damage, speed))));
    }

    private static DeferredHolder<ArmorMaterial, ArmorMaterial> registerArmorMaterial(
            String name, int helmet, int chestplate, int leggings, int boots,
            int enchantmentValue, float toughness, float knockbackResistance,
            Supplier<Ingredient> repairIngredient) {
        return ARMOR_MATERIALS.register(name, () -> {
            Map<ArmorItem.Type, Integer> defense = new EnumMap<>(ArmorItem.Type.class);
            defense.put(ArmorItem.Type.HELMET, helmet);
            defense.put(ArmorItem.Type.CHESTPLATE, chestplate);
            defense.put(ArmorItem.Type.LEGGINGS, leggings);
            defense.put(ArmorItem.Type.BOOTS, boots);
            return new ArmorMaterial(
                    defense,
                    enchantmentValue,
                    SoundEvents.ARMOR_EQUIP_DIAMOND,
                    repairIngredient,
                    List.of(new ArmorMaterial.Layer(ResourceLocation.fromNamespaceAndPath(MODID, name))),
                    toughness,
                    knockbackResistance);
        });
    }

    private static DeferredItem<ArmorItem> registerArmor(
            String name, DeferredHolder<ArmorMaterial, ArmorMaterial> material,
            ArmorItem.Type type, int durabilityMultiplier) {
        return ITEMS.register(name, () -> new ArmorItem(material, type,
                new Item.Properties().durability(type.getDurability(durabilityMultiplier))));
    }
}
