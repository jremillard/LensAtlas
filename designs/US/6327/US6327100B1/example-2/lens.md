# Zoom lens, 8 elements, 38.9 to 131 mm, f/5.52 to 12.6

- lens: US6327100B1/example-2
- source: US6327100B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131
- f_number: 5.52 to 12.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.9 to 131 mm at f/5.52 to 12.6. The table gives 3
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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 5.52 | not given | 2 | 9.71 | 7.095895 |
| 2 | 68 | 8.04 | not given | 6.44212 | 5.01726 | 22.612279 |
| 3 | 131 | 12.6 | not given | 10.56895 | 0.95 | 54.26418 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9328 | 2.5 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -39.2551 | 0.1 | air |  |
| 3 | -42.3641 | 1 | 1.8044 / 39.59 | element 2 |
| 4 | 79.7481 | d4 | air |  |
| 5 | -16.1092 | 1.1765 | 1.788 / 47.37 | element 3, asphere |
| 6 | -21.3362 | 0.735 | air |  |
| 7 | infinity | 1.7308 | air | stop |
| 8 | 29.5907 | 0.3504 | 1.7859 / 44.2 | element 4 |
| 9 | 9.8792 | 3.3513 | 1.57099 / 50.8 | element 5 |
| 10 | -17.8029 | d10 | air | asphere |
| 11 | -8.7279 | 0.75 | 1.7725 / 49.6 | element 6, asphere |
| 12 | -52.0458 | 0 | air |  |
| 13 | -52.0458 | 3.88 | 1.72825 / 28.46 | element 7 |
| 14 | -13.6204 | 0.45 | air |  |
| 15 | -11.6124 | 1.5 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -32.3823 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.9607E-06 | -7.3702E-08 | 1.4985E-09 | -1.4135E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 4.3785E-05 | -2.2319E-06 | 2.7917E-08 | -2.5374E-10 |
| 11 | 0 | 1.2373E-04 | -3.415E-06 | 1.2137E-07 | -1.2989E-09 |
| 15 | 0 | 2.8188E-05 | 1.0906E-06 | -1.1822E-08 | 1.0684E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.61 | mm | 0.0904 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.26 | mm | 0.217 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the term A4 of surface 1 is -3.9607E-06, the text of the patent has
  -3.9607E-11. With the printed number the light misses the common point on the axis by 3.4 mm at the
  longest focal length, with the corrected one by less than 0.4 mm, as in the other examples.
