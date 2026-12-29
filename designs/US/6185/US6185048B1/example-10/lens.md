# Zoom lens, 8 elements, 5.502 to 15.873 mm, f/2.78 to 4.35

- lens: US6185048B1/example-10
- source: US6185048B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.502 to 15.873
- f_number: 2.78 to 4.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 5.502 to 15.873 mm at f/2.78 to 4.35. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.502 | 2.777 | not given | 0.983 | 8.3593 | 6.5283 | 2.2562 | 4.979326 |
| 2 | 9.509 | 3.341 | not given | 5.3731 | 3.9739 | 4.2008 | 3.7723 | 5.788457 |
| 3 | 15.873 | 4.352 | not given | 8.0323 | 1.3 | 0.936 | 5.1579 | 7.699792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5657 | 3.6105 | 1.48749 / 70.23 | element 1 |
| 2 | 570.4842 | d2 | air |  |
| 3 | 33.891 | 0.8356 | 1.84666 / 23.78 | element 2 |
| 4 | 5.4863 | 2.6452 | air |  |
| 5 | -13.8594 | 0.8 | 1.48749 / 70.23 | element 3 |
| 6 | 7.7346 | 2.602 | 1.84666 / 23.78 | element 4 |
| 7 | 423.2622 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 8.6181 | 3.347 | 1.56384 / 60.67 | element 5, asphere |
| 10 | -16.8991 | 0.1208 | air |  |
| 11 | 7.7569 | 2.8653 | 1.7725 / 49.6 | element 6 |
| 12 | 258.5476 | 0.7 | 1.84666 / 23.78 | element 7 |
| 13 | 4.5291 | d13 | air |  |
| 14 | 9.7155 | 2.4486 | 1.56384 / 60.67 | element 8, asphere |
| 15 | -47.1886 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.2184 | -3.1865E-04 | 2.3167E-07 | 1.3223E-08 | 1.92E-10 |
| 14 | 0 | -1.1041E-04 | -2.7188E-06 | 3.7776E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.502 | mm | 0.022 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 9.509 | mm | 0.038 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 15.873 | mm | 0.0635 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
