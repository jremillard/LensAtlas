# Zoom lens, 12 elements, 9.184 to 71.664 mm, f/2

- lens: US5870231A/embodiment-5
- source: US5870231A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.184 to 71.664
- f_number: 2
- half_field_deg: 24.88 to 3.19
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.184 to 71.664 mm at f/2, with a half field of 24.88
to 3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.1839 | 2 | 24.88 | 1.5 | 40.2665 | 5.6148 | 8.310531 |
| 2 | 25.4699 | 2 | 9.1 | 24.314 | 17.4506 | 2.2756 | 11.654081 |
| 3 | 71.6636 | 2 | 3.185 | 40.2665 | 1.5 | 5.1709 | 8.752545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.0219 | 2 | 1.81264 / 25.43 | element 1 |
| 2 | 46.9449 | 6.4925 | 1.57098 / 71.3 | element 2 |
| 3 | 6147.6174 | 0.1 | air |  |
| 4 | 38.1539 | 4.6362 | 1.57098 / 71.3 | element 3 |
| 5 | 89.2921 | d5 | air |  |
| 6 | 122.7242 | 1.2 | 1.60548 / 60.7 | element 4 |
| 7 | 11.1739 | 6.4347 | air |  |
| 8 | -25.8509 | 1.2 | 1.60548 / 60.7 | element 5 |
| 9 | 60.8049 | 0.15 | air |  |
| 10 | 25.0389 | 2.5005 | 1.84281 / 21 | element 6 |
| 11 | 73.3906 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 41.5393 | 2.5 | 1.6052 / 65.48 | element 7 |
| 14 | -23.1523 | 4.3883 | air |  |
| 15 | -14.2694 | 1.5 | 1.67158 / 33.04 | element 8 |
| 16 | -272.406 | 0.15 | air |  |
| 17 | 21.9464 | 5.7191 | 1.6052 / 65.48 | element 9 |
| 18 | 16340.0003 | d18 | air |  |
| 19 | 264.4363 | 5.9598 | 1.6052 / 65.48 | element 10 |
| 20 | -20.9687 | 0.1904 | air |  |
| 21 | 25.7396 | 2.5 | 1.6052 / 65.48 | element 11 |
| 22 | -76.4829 | 1.4358 | air |  |
| 23 | -17.3352 | 2 | 1.67158 / 33.04 | element 12 |
| 24 | -98.2036 | 2 | air |  |
| 25 | infinity | 5 | 1.51825 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1839 | mm | 0.0367 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 25.4699 | mm | 0.102 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 71.6636 | mm | 0.287 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
