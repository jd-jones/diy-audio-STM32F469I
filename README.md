# diy-audio-STM32F469I
Audio player using Zephyr and the STM32F469I development board

Prelim:
```
source ~/zephyrproject/.venv/bin/activate
```

To build:
```
west build -p always -b stm32f469i_disco
```

To flash:
```
west flash --runner openocd
```

Notes:
* Final devicetree is located at `./build/zephyr/zephyr.dts`
* Pin control definitions are located at `<zephyr>/modules/hal/stm32/dts/st/f4/stm32f469nihx-pinctrl.dtsi`
