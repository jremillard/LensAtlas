# Super-8 zoom lens with afocal front part, 11 elements, 0.575 to 1.8 mm

- lens: USRE29237E/table-i
- source: USRE29237E
- example: Table I, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.575 to 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for Super-8 film cameras from a reissued patent of 1977. A positive, a negative and a
positive group form an afocal front part with changing magnification; the main lens of four elements
behind it stands still. 11 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it. The description says
  it lies between surfaces 13 and 14.
- Aperture: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: image heights up to 0.22.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d11 | d21 |
|---|---|---|---|---|
| 1 | 0.575 | 0.0425 | 0.9564 | 0.59 |
| 2 | 1.018 | 0.6174 | 0.6338 | 0.59 |
| 3 | 1.8 | 0.9417 | 0.0645 | 0.59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.308 | 0.08 | 1.805 / 25.4 | element 1 |
| 2 | 1.75 | 0.07 | air |  |
| 3 | 2.104 | 0.28 | 1.603 / 60.6 | element 2 |
| 4 | -25.054 | 0.01 | air |  |
| 5 | 1.66 | 0.28 | 1.658 / 50.9 | element 3 |
| 6 | -30.293 | d6 | air |  |
| 7 | 7.378 | 0.06 | 1.658 / 50.9 | element 4 |
| 8 | 0.648 | 0.14 | air |  |
| 9 | -1.31 | 0.06 | 1.670 / 47.1 | element 5 |
| 10 | 0.8 | 0.14 | 1.805 / 25.4 | element 6 |
| 11 | 23.022 | d11 | air |  |
| 12 | 1.767 | 0.1 | 1.689 / 49.5 | element 7 |
| 13 | -17.389 | 0.5 | air |  |
| 14 | 0.544 | 0.18 | 1.713 / 53.8 | element 8 |
| 15 | -5.043 | 0.11 | air |  |
| 16 | -0.985 | 0.2 | 1.785 / 26.1 | element 9 |
| 17 | 0.474 | 0.2 | air |  |
| 18 | -2.559 | 0.12 | 1.641 / 60.1 | element 10 |
| 19 | -0.744 | 0.01 | air |  |
| 20 | 0.69 | 0.17 | 1.641 / 60.1 | element 11 |
| 21 | -4.02 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.575 | mm | 0.0023 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 1.018 | mm | 0.0041 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 1.8 | mm | 0.0072 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d6 and d11 are missing in the text of the patent: only the heads "f min, f M, f max"
  are left. They are calculated here from two demands: the focal length must be the printed one, and
  the light must leave the afocal front part parallel, as the patent says. There is just one answer
  for each position. The front group moves forward and back, the negative group moves steadily to
  the rear, as the patent describes.
- The printed distance s' = 0.59 of the picture is the last thickness; the paraxial focus is at
  0.581.
- The patent gives the lengths without a unit. The picture has the diagonal 0.440 in the same unit,
  so for Super-8 film (7.1 mm) the unit is about 16 mm.
- The description says the stop is between the third group and the main lens, in the space d13; the
  place is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
