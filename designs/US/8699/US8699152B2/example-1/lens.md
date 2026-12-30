# Projection zoom lens, 17 elements, 1 to 1.86 mm

- lens: US8699152B2/example-1
- source: US8699152B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.86
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 17 elements with spherical surfaces only. The focal length is 1 to 1.86 mm, with
a half field of 38.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 21.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d16 | d18 | d21 | d30 | d34 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 38.1 | 0.8 | 2.204 | 0.128 | 1.06 | 0.021 | 2.53384e-05 | 283.326 |
| 2 | 1.44 | not given | not given | 0.206 | 1.3 | 1.439 | 0.311 | 0.954 | 0.0009434138 | 406.573 |
| 3 | 1.86 | not given | not given | 0.11 | 0.03 | 1.794 | 0.343 | 1.934 | 0.0002022517 | 526.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.736 | 0.132 | 1.8052 / 25.42 |  |
| 2 | 2.289 | 0.322 | air |  |
| 3 | 3.471 | 0.449 | 1.7725 / 49.60 |  |
| 4 | 21.328 | 0.013 | air |  |
| 5 | 3.207 | 0.098 | 1.7725 / 49.60 |  |
| 6 | 1.6 | 0.357 | air |  |
| 7 | 5.846 | 0.085 | 1.7725 / 49.60 |  |
| 8 | 2.112 | 0.306 | air |  |
| 9 | -14.471 | 0.073 | 1.6968 / 55.53 |  |
| 10 | 3.793 | 0.269 | air |  |
| 11 | -3.772 | 0.077 | 1.618 / 63.33 |  |
| 12 | 11.312 | 0.496 | 1.738 / 32.26 |  |
| 13 | -7.879 | d13 | air |  |
| 14 | 4.732 | 0.086 | 1.7283 / 28.46 |  |
| 15 | 1.556 | 0.683 | 1.738 / 32.26 |  |
| 16 | -5.998 | d16 | air |  |
| 17 | 3.484 | 0.226 | 1.6968 / 55.53 |  |
| 18 | -25.065 | d18 | air |  |
| 19 | -3.673 | 0.054 | 1.4875 / 70.23 |  |
| 20 | -23.5 | 0.043 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | -19.34 | 0.055 | 1.6727 / 32.17 |  |
| 23 | 2.049 | 0.031 | air |  |
| 24 | 3.023 | 0.288 | 1.497 / 81.61 |  |
| 25 | -1.668 | 0.069 | air |  |
| 26 | -1.13 | 0.06 | 1.788 / 47.37 |  |
| 27 | 3.739 | 0.384 | 1.497 / 81.61 |  |
| 28 | -1.715 | 0.009 | air |  |
| 29 | 8.74 | 0.47 | 1.497 / 81.61 |  |
| 30 | -1.609 | d30 | air |  |
| 31 | 8.055 | 0.219 | 1.7859 / 44.20 |  |
| 32 | -8.148 | 0.392 | air |  |
| 33 | infinity | 3.404 | 1.5163 / 64.14 | plane plate |
| 34 | infinity | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.44 | mm | 0.00576 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.86 | mm | 0.00744 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.447, 0.463 and 0.514 as diameters of the variable aperture at the three
  positions. They give the same F-number at every position, as the text says: F/5.6 if they are
  diameters, F/2.8 if they are radii. In US8179607B2, a patent of the same company with an F-number,
  the printed values are radii, so F/2.8 is likely.
- The table was read by an AI from the text of the patent and traced before it was taken.
