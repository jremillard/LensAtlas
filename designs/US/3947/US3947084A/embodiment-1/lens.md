# Infrared zoom telescope, 6 elements, 3.33x to 20x

- lens: US3947084A/embodiment-1
- source: US3947084A
- example: Tables I and II in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 10
- reading: AI

## Description

A zoom telescope for heat cameras by Hughes Aircraft. It stands in front of a camera and takes in
and gives out parallel light. Two groups move; the single front lens and the eyepiece of two lenses
stand still. This one is made of germanium with one lens of zinc selenide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the infrared range of the lens, about 10 µm.
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an exit pupil of 5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the exit pupil.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 20 | 1.3 | 237.0836 | 374.3452 | 24.9936 |
| 2 | 15 | 1.73 | 236.4486 | 340.9442 | 59.0296 |
| 3 | 10 | 2.6 | 214.249 | 324.0532 | 98.0948 |
| 4 | 5 | 5.2 | 109.9312 | 385.445 | 141.0462 |
| 5 | 3.3333 | 7.8 | 19.05 | 463.2198 | 154.1526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 460.9846 | 21.59 | 4 | element 1 |
| 2 | 634.6444 | d2 | air |  |
| 3 | 123.9266 | 8.89 | 4 | element 2 |
| 4 | 112.9538 | 36.4744 | air |  |
| 5 | -620.4712 | 8.89 | 2.41 | element 3 |
| 6 | -1165.8854 | d6 | air |  |
| 7 | 130.4544 | 8.89 | 4 | element 4 |
| 8 | 195.2498 | d8 | air |  |
| 9 | -86.1822 | 3.556 | 4 | element 5 |
| 10 | -80.9244 | 0.254 | air |  |
| 11 | 66.04 | 4.064 | 4 | element 6 |
| 12 | 97.6884 | 32.9692 | air |  |
| 13 | infinity | 0 | air | exit pupil, stop,  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 20 |  | 0.6 | printed | Tables I and II in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 15 |  | 0.45 | printed | Tables I and II in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles | 10 |  | 0.3 | printed | Tables I and II in text.md |
| gamma_4 | angular magnification, absolute value | position 4, small angles | 5 |  | 0.15 | printed | Tables I and II in text.md |
| gamma_5 | angular magnification, absolute value | position 5, small angles | 3.3333 |  | 0.1 | printed | Tables I and II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 1.5 x 2.125 degrees at 20 times, 9 x 12.75 degrees at 3 1/3 times, and
  always 30 x 42.5 degrees at the exit. The table has half of the diagonal; the three values between
  are the field at the exit divided by the magnification.
- The table gives 20.4, 15.3, 10.1, 5.04 and 3.37 times: the printed magnifications are rounded
  numbers, so the tolerance is 3 %.
- The light leaves parallel within 0.7 dioptres at all five positions, and the three moving spaces
  add up to 25.056 inches each time. One wrong number would break that.
- The patent prints the smallest magnification as 3 1/3.
- The patent names 8 to 12 µm as the wave band. Its indices 4.00 and 2.41 are those of germanium and
  zinc selenide near 10 µm.
- The table was read by an AI from the text of the patent and traced before it was taken.
