# Zoom lens, 8 elements, 3.43 to 12.01 mm, f/1.84 to 3.27

- lens: US10809505B2/example-2
- source: US10809505B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 12.01
- f_number: 1.84 to 3.27
- half_field_deg: 65.98 to 17.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 10 aspheric surfaces. The focal length is 3.43 to 12.01 mm at f/1.84 to
3.27, with a half field of 65.98 to 17.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.43 | 1.84 | 65.985 | 21.38 | 2.4 | 3.8 |
| 2 | 6.42 | 2.46 | 33.335 | 9.93 | 4.14 | 8.01 |
| 3 | 12.01 | 3.27 | 17.685 | 1.5 | 11.69 | 7.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.638 | 1.4 | 1.6516 / 58.55 | element 1 |
| 2 | 8 | 6.88 | air |  |
| 3 | -40.057 | 1.6 | 1.53071 / 55.69 | element 2, asphere |
| 4 | 8 | 2.16 | air | asphere |
| 5 | 23.822 | 2.45 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -66.569 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.546 | 2.56 | 1.854 / 40.39 | element 4, asphere |
| 9 | -598.662 | 1.55 | air | asphere |
| 10 | 17.341 | 0.85 | 2.00069 / 25.46 | element 5 |
| 11 | 5.756 | 4.39 | 1.4565 / 90.27 | element 6 |
| 12 | -14.055 | d12 | air |  |
| 13 | 85.891 | 0.85 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 9.071 | d14 | air | asphere |
| 15 | 13.277 | 2.86 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -13.247 | 1.5 | air | asphere |
| 17 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.51 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.67638E-05 | -2.50591E-06 | 0 |
| 4 | -0.128 | -2.48684E-04 | -7.24288E-06 | 0 |
| 5 | 0 | -9.65078E-06 | -2.91069E-06 | 0 |
| 6 | 0 | -6.27705E-05 | -1.97747E-06 | 0 |
| 8 | 0 | -4.20754E-05 | 1.60369E-08 | 0 |
| 9 | 0 | 1.38009E-04 | -5.03704E-08 | 0 |
| 13 | 0 | -1.15901E-03 | 1.53246E-05 | 0 |
| 14 | 0 | -1.06286E-03 | 7.08004E-06 | 0 |
| 15 | 0 | 3.753E-04 | 7.09008E-10 | 0 |
| 16 | 0 | 1.15059E-03 | -9.39135E-06 | 9.13311E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.985 deg, position 1 | 4.01 | mm | 0.0802 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 6.42 | mm | 0.0257 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
