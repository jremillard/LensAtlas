# Zoom lens, 8 elements, 39.8 to 117.769 mm, f/5.572 to 14.526

- lens: US6396643B1/example-3
- source: US6396643B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.8 to 117.769
- f_number: 5.572 to 14.526
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 6
aspheric surfaces. The focal length is 39.8 to 117.769 mm at f/5.572 to 14.526. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 39.8 | 5.572 | not given | 9.2956 | 8.412 |
| 2 | 72.999 | 9.477 | not given | 3.5626 | 35.166 |
| 3 | 117.769 | 14.526 | not given | 0.95 | 71.243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.1787 | 0.6 | 1.70626 / 49.99 | element 1 |
| 2 | -24.6144 | 0.2 | air |  |
| 3 | 11.5646 | 2.7 | 1.49700 / 81.54 | element 2, asphere |
| 4 | -11.1426 | 0.2361 | air |  |
| 5 | -9.9083 | 0.77 | 1.60300 / 65.44 | element 3 |
| 6 | -12.7012 | 0.4047 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 90.7359 | 0.777 | 1.74100 / 52.64 | element 4 |
| 9 | 18.3699 | 2.7717 | 1.53996 / 59.46 | element 5 |
| 10 | -1652.9569 | d10 | air | asphere |
| 11 | -18.3019 | 1.3211 | 1.78590 / 44.20 | element 6, asphere |
| 12 | -68.6109 | 0.6422 | air |  |
| 13 | 36.4765 | 3.6 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -151.7592 | 4.296 | air | asphere |
| 15 | -9.0364 | 2.0897 | 1.77250 / 49.60 | element 8, asphere |
| 16 | -21.4648 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 3.0023E-04 | 1.4291E-06 | -6.6594E-09 | 3.6308E-09 |
| 11 | 0 | 7.862E-04 | -1.6924E-05 | 2.3909E-07 | -9.2992E-10 |
| 13 | -38.1604 | -7.9297E-04 | 7.3176E-06 | 1.1123E-07 | -2.4001E-09 |
| 14 | 0 | -3.9545E-04 | -1.0773E-07 | 9.5077E-08 | -8.8503E-10 |
| 15 | 0 | -4.5758E-05 | -1.424E-07 | -2.7511E-09 | 4.398E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.8 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 72.999 | mm | 0.292 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 117.769 | mm | 0.471 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The index of element 8 is printed as 1.17250. With 1.77250, as in the sister patent US6717741B2,
  the printed focal lengths and image distances come out.
- A8 of surface 14 is printed as "9.35077 110^-8". The sister patent US6717741B2 prints 9.5077e-8,
  which is taken.
