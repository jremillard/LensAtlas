# Zoom lens, 10 elements, 1 to 3.37 mm, f/2.89 to 5.87

- lens: US10551601B2/example-3
- source: US10551601B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.37
- f_number: 2.89 to 5.87
- half_field_deg: 44 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and a manufacturing
method of the zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 1 to 3.37
mm at f/2.89 to 5.87, with a half field of 44 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.89 | 44 | 1.90947 | 0.07479 | 0.27637 | 1.11507 |
| 2 | 1.53 | 3.57 | 30.8 | 1.03034 | 0.13747 | 0.40612 | 1.43886 |
| 3 | 3.37 | 5.87 | 14.8 | 0.04886 | 0.49243 | 0.33772 | 2.70424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0676 | 0.0736 | 1.8061 / 40.77 | element 1 |
| 2 | 0.866 | 0.5399 | air | asphere |
| 3 | -3.5156 | 0.0614 | 1.72916 / 54.61 | element 2 |
| 4 | 7.1326 | 0.0123 | air |  |
| 5 | 2.0247 | 0.1902 | 1.80809 / 22.74 | element 3 |
| 6 | 13.135 | d6 | air |  |
| 7 | 0.9075 | 0.2209 | 1.59201 / 67.05 | element 4, asphere |
| 8 | -9.6052 | 0.1411 | air | asphere |
| 9 | infinity | 0.0123 | air | stop |
| 10 | 0.9301 | 0.1902 | 1.62299 / 58.12 | element 5 |
| 11 | -4.1799 | 0.0491 | 1.801 / 34.92 | element 6 |
| 12 | 0.644 | 0.0982 | air |  |
| 13 | 4.9082 | 0.0859 | 1.58913 / 61.22 | element 7 |
| 14 | -4.9775 | 0.0307 | air |  |
| 15 | 3.0676 | 0.092 | 1.58913 / 61.22 | element 8 |
| 16 | -10.3052 | d16 | air |  |
| 17 | -6.1353 | 0.0491 | 1.58913 / 61.22 | element 9 |
| 18 | 3.4411 | d18 | air |  |
| 19 | 2.4541 | 0.1104 | 1.62263 / 58.19 | element 10, asphere |
| 20 | 5.4478 | d20 | air |  |
| 21 | infinity | 0.043 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.092 | air |  |
| 23 | infinity | 0.043 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.0307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.1855 | 6.2428E-03 | 2.17041E-02 | 0 |
| 7 | 0 | -1.15156E-01 | -6.71093E-02 | -1.33516E-01 |
| 8 | 0 | 4.43207E-03 | 0 | 0 |
| 19 | 0 | -2.42479E-02 | 2.00563E-02 | 9.42333E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.29 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.0 deg, position 1 | 0.81 | mm | 0.0162 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.53 | mm | 0.00612 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.62 | mm | 0.00648 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 3.37 | mm | 0.0135 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.88 | mm | 0.0115 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
