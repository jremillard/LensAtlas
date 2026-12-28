# Zoom lens, 12 elements, 5.07 to 18 mm, f/3.52 to 5.17

- lens: US8270090B2/example-2
- source: US8270090B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 18
- f_number: 3.52 to 5.17
- half_field_deg: 40.4 to 11.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.07 to 18 mm at f/3.52
to 5.17, with a half field of 40.4 to 11.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.52 | 40.395 | 0.5 | 11.7 | 5.5 | 1.51 |
| 2 | 9.4 | 4.62 | 22.32 | 7.05 | 5.15 | 3.99 | 3.03 |
| 3 | 18 | 5.17 | 11.73 | 11.7 | 0.5 | 2.05 | 4.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.416 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.417 | 2.15 | air |  |
| 3 | infinity | 8.2 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 16.426 | 2.83 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -19.89 | 0.5 | 1.84666 / 23.78 | element 3, asphere |
| 7 | -20.766 | d7 | air | asphere |
| 8 | 132.028 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.73 | 1.1 | air |  |
| 10 | -18.656 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 9.229 | 1.03 | 1.92286 / 20.88 | element 6 |
| 12 | 18612.351 | d12 | air |  |
| 13 | 7.419 | 1.55 | 1.59201 / 67.02 | element 7, asphere |
| 14 | -382.725 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 7.573 | 2.29 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -8.645 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -13.989 | d18 | air |  |
| 19 | -19.406 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.287 | 2.4 | 1.497 / 81.54 | element 11 |
| 21 | 14.998 | 0.9 | air |  |
| 22 | 17.389 | 1.81 | 1.84666 / 23.78 | element 12 |
| 23 | -263.974 | 3.46 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.00709E-05 | -2.05451E-06 | 5.32718E-08 | -1.05841E-09 |
| 6 | 0 | -1.04156E-04 | -1.34664E-06 | 0 | 0 |
| 7 | 0 | -3.78501E-05 | -1.99585E-06 | 5.28166E-08 | -9.43976E-10 |
| 13 | 0 | -1.004E-04 | -2.48065E-05 | 5.44127E-06 | -1.24851E-07 |
| 14 | 0 | 2.01933E-04 | -2.70624E-05 | 7.50465E-06 | -2.28331E-07 |
| 16 | 0 | -5.08693E-04 | -2.87324E-05 | 4.03028E-06 | -2.26882E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.395 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.99 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.98 | mm | 0.0199 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful values** `bf_2` (calculated 4.95759), `bf_3` (calculated 5.00444): paraxial focus of
  the printed 2-decimal spaces differs from the printed BF by about 0.03.
