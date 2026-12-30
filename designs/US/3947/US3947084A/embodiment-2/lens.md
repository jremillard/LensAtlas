# Infrared zoom telescope, 6 elements, 21x to 118x

- lens: US3947084A/embodiment-2
- source: US3947084A
- example: Tables III and IV in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 4
- reading: AI

## Description

A zoom telescope for heat cameras by Hughes Aircraft. It stands in front of a camera and takes in
and gives out parallel light. Two groups move; the single front lens and the eyepiece of two lenses
stand still. This one is for the range from 3 to 5 µm, with lenses of silicon, zinc sulfide and
germanium.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the infrared range of the lens, about 4 µm.
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an exit pupil of 5 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the exit pupil.

| position | angular magnification | d2 | d6 | d8 |
|---|---|---|---|---|
| 1 | 118 | 223.3168 | 316.1792 | 16.7132 |
| 2 | 89 | 211.3534 | 314.4012 | 30.4546 |
| 3 | 60 | 178.2318 | 333.0194 | 44.9326 |
| 4 | 33 | 96.4438 | 401.3454 | 58.42 |
| 5 | 21 | 15.2146 | 477.3676 | 63.627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 792.48 | 17.78 | 3.4255 | element 1 |
| 2 | 1987.3722 | d2 | air |  |
| 3 | 121.412 | 10.16 | 3.4255 | element 2 |
| 4 | 127.9398 | 33.2994 | air |  |
| 5 | 226.7966 | 7.62 | 2.252 | element 3 |
| 6 | 117.8814 | d6 | air |  |
| 7 | 70.0786 | 3.048 | 3.4255 | element 4 |
| 8 | 124.2314 | d8 | air |  |
| 9 | -9.72058 | 1.27 | 4.0244 | element 5 |
| 10 | -8.53186 | 0.254 | air |  |
| 11 | 5.54482 | 1.143 | 4.0244 | element 6 |
| 12 | 5.5499 | 4.2672 | air |  |
| 13 | infinity | 0 | air | exit pupil, stop,  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 118 |  | 8.26 | printed | Tables III and IV in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 89 |  | 6.23 | printed | Tables III and IV in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles | 60 |  | 4.2 | printed | Tables III and IV in text.md |
| gamma_4 | angular magnification, absolute value | position 4, small angles | 33 |  | 2.31 | printed | Tables III and IV in text.md |
| gamma_5 | angular magnification, absolute value | position 5, small angles | 21 |  | 1.47 | printed | Tables III and IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals: 3.42 for silicon, 4.02 for germanium and 2.25 for
  zinc sulfide. That is not enough for 118 times: with them the table gives 163 times and light that
  is not parallel. The indices here are known values of the three materials near 4 µm.
- With these indices the table gives 116.7, 90.5, 62.7, 34.3 and 22.3 times. The printed
  magnifications are rounded or nominal, so the tolerance is 7 %.
- The light leaves with -2 to 14 dioptres, which is little for so strong an eyepiece, and the moving
  spaces add up to 21.898 inches each time.
- The table was read by an AI from the text of the patent and traced before it was taken.
