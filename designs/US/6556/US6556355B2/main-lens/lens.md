# Zoom lens, 20 elements, 1 to 16.5 mm

- lens: US6556355B2/main-lens
- source: US6556355B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Mount conversion adaptor lens". It has
20 elements with spherical surfaces only. The focal length is 1 to 16.5 mm, with a half field of
32.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d7 | d15 | d18 | d36 |
|---|---|---|---|---|---|---|
| 1 | 1 | 32.5 | 0.11 | 5.76 | 0.27 | 4.419853 |
| 2 | 4 | not given | 3.86 | 1.56 | 0.71 | 4.432416 |
| 3 | 16.5 | not given | 5.55 | 0.41 | 0.17 | 4.4419 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -165.244 | 0.26 | 1.80517 / 25.4 | element 1 |
| 2 | 9.144 | 1.4 | 1.48749 / 70.2 | element 2 |
| 3 | -19.89 | 0.77 | air |  |
| 4 | 11.027 | 0.8 | 1.61772 / 49.8 | element 3 |
| 5 | -181.768 | 0.01 | air |  |
| 6 | 6.548 | 0.7 | 1.74319 / 49.3 | element 4 |
| 7 | 18.816 | d7 | air |  |
| 8 | 11.159 | 0.09 | 1.8348 / 42.7 | element 5 |
| 9 | 1.565 | 0.52 | air |  |
| 10 | -12.614 | 0.09 | 1.80609 / 40.9 | element 6 |
| 11 | 3.204 | 0.33 | air |  |
| 12 | 2.523 | 0.54 | 1.84665 / 23.9 | element 7 |
| 13 | -3.981 | 0.03 | air |  |
| 14 | -3.272 | 0.09 | 1.834 / 37.1 | element 8 |
| 15 | 5.123 | d15 | air |  |
| 16 | -2.746 | 0.09 | 1.79951 / 42.2 | element 9 |
| 17 | 3.029 | 0.38 | 1.84665 / 23.9 | element 10 |
| 18 | -135.5 | d18 | air |  |
| 19 | infinity | 0.35 | air | stop |
| 20 | -15.533 | 0.47 | 1.51454 / 54.6 | element 11 |
| 21 | -3.228 | 0.01 | air |  |
| 22 | 8.163 | 0.51 | 1.51454 / 54.6 | element 12 |
| 23 | -8.163 | 0.02 | air |  |
| 24 | 5.067 | 0.84 | 1.48749 / 70.2 | element 13 |
| 25 | -3.807 | 0.22 | 1.80609 / 40.9 | element 14 |
| 26 | 55.632 | 1.04 | air |  |
| 27 | 36.96 | 0.5 | 1.5168 / 64.2 | element 15 |
| 28 | -5.178 | 1.29 | air |  |
| 29 | 3.349 | 0.71 | 1.53172 / 48.9 | element 16 |
| 30 | -3.349 | 0.14 | 1.834 / 37.1 | element 17 |
| 31 | 2.622 | 0.26 | air |  |
| 32 | 6.254 | 0.7 | 1.48749 / 70.2 | element 18 |
| 33 | -2.038 | 0.14 | 1.79951 / 42.2 | element 19 |
| 34 | -7.276 | 0.02 | air |  |
| 35 | 7.59 | 0.6 | 1.51824 / 58.9 | element 20 |
| 36 | -2.765 | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1, in text.md |
| f_2 | focal length | position 2 | 4 | mm | 0.016 | printed | Table 1, in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
