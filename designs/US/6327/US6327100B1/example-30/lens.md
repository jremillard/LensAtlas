# Zoom lens, 11 elements, 38.9 to 201.579 mm, f/4.8 to 15.627

- lens: US6327100B1/example-30
- source: US6327100B1
- example: Example 30 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 201.579
- f_number: 4.8 to 15.627
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 9
aspheric surfaces. The focal length is 38.9 to 201.579 mm at f/4.8 to 15.627. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d5 | d7 | d10 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.8 | 1.27 | 2 | 0.9 | 2.99882 | 0.15081 | 10.03359 | 7.116 |
| 2 | 71.362 | 8.146 | 2.89033 | 1.63 | 2.73016 | 1.44677 | 0.1 | 7.68677 | 27.103 |
| 3 | 201.579 | 15.627 | 0.77 | 19.05125 | 0.88 | 13.21403 | 0.42017 | 0.55 | 53.165 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5678 | 1.05 | 1.58144 / 40.75 | element 1 |
| 2 | 22.9631 | d2 | air |  |
| 3 | -216.5376 | 2.05 | 1.497 / 81.54 | element 2, asphere |
| 4 | -11.5136 | 0.5 | 1.801 / 34.97 | element 3 |
| 5 | -24.921 | d5 | air | asphere |
| 6 | -17.6659 | 0.9 | 1.7725 / 49.6 | element 4, asphere |
| 7 | -88.9985 | d7 | air |  |
| 8 | infinity | 0.6 | air | stop |
| 9 | 62.6527 | 1.45 | 1.69895 / 30.13 | element 5, asphere |
| 10 | -19.3662 | d10 | air |  |
| 11 | -21.532 | 0.65 | 1.788 / 47.37 | element 6 |
| 12 | 11.5159 | 2.25 | 1.497 / 81.54 | element 7 |
| 13 | -19.2137 | d13 | air | asphere |
| 14 | 27.5724 | 4.1 | 1.497 / 81.54 | element 8 |
| 15 | -11.62 | d15 | air | asphere |
| 16 | -11.5986 | 0.73 | 1.7725 / 49.6 | element 9, asphere |
| 17 | 39.7469 | 0.05 | air |  |
| 18 | 46.2208 | 3.45 | 1.72151 / 29.23 | element 10 |
| 19 | -23.2175 | 3.77 | air | asphere |
| 20 | -11.2583 | 0.55 | 1.788 / 47.37 | element 11, asphere |
| 21 | -35.667 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.8379E-05 | -3.4837E-07 | 7.4622E-09 | -1.0236E-10 |
| 5 | 0 | -5.6224E-05 | -2.4072E-07 | 5.206E-09 | -6.5536E-11 |
| 6 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -2.6617E-05 | 1.199E-08 | 1.5381E-08 | -3.7377E-10 |
| 13 | 0 | 6.9157E-05 | 1.7878E-06 | 1.9695E-09 | 9.1711E-10 |
| 15 | 0 | 3.0974E-07 | -9.7504E-07 | -8.0093E-09 | -4.7999E-12 |
| 16 | 0 | 2.4183E-04 | 8.31E-07 | -2.0799E-08 | 1.6817E-10 |
| 19 | 0 | -9.273E-06 | 8.2199E-07 | -1.4913E-08 | 7.4949E-11 |
| 20 | 0 | -5.6465E-05 | 2.4101E-07 | -6.8726E-09 | 4.5832E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Example 30 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.116 | mm | 0.2334 | printed | Example 30 in text.md |
| f_2 | focal length | position 2 | 71.362 | mm | 0.285 | printed | Example 30 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.103 | mm | 0.428172 | printed | Example 30 in text.md |
| f_3 | focal length | position 3 | 201.579 | mm | 0.806 | printed | Example 30 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 53.165 | mm | 1.209474 | printed | Example 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A10 of surface 3 is -1.0236E-10 and that of surface 13 is
  +9.1711E-10, the text has both with the opposite sign. Example 29 is nearly the same lens and has
  these signs; only with them does the light meet in one point on the axis at all three positions.
- The numbers give focal lengths up to 0.35 % longer than printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
