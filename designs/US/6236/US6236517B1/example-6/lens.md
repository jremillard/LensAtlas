# Zoom lens, 10 elements, 28.86 to 101.39 mm, f/4.33 to 9.06

- lens: US6236517B1/example-6
- source: US6236517B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 101.39
- f_number: 4.33 to 9.06
- half_field_deg: 36.85 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.86 to 101.39 mm at f/4.33 to 9.06, with a half field of 36.85 to
12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.86 | 4.33 | 36.85 | 2.58 | 8.1 | 3.19 | 3.31 | 7.73 | 5.760924 |
| 2 | 54.1 | not given | not given | 2.02 | 5.59 | 5.94 | 5.68 | 2.31 | 26.26784 |
| 3 | 101.39 | 9.06 | 12.05 | 2.92 | 0.99 | 6.94 | 7.36 | 0.99 | 57.04999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.81 | 2.4 | 1.84665 / 23.8 | element 1 |
| 2 | 1346.34 | d2 | air |  |
| 3 | -48.28 | 1.2 | 1.6779 / 54.9 | element 2 |
| 4 | 20.69 | d4 | air | asphere |
| 5 | 14.96 | 1.8 | 1.80609 / 41 | element 3 |
| 6 | 17.37 | 3.3 | 1.58913 / 61.2 | element 4 |
| 7 | -20.02 | 1 | 1.84665 / 23.8 | element 5 |
| 8 | -48.6 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -20.16 | 1.2 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -63.02 | d11 | air |  |
| 12 | 283.18 | 4.9 | 1.73077 / 40.6 | element 7 |
| 13 | -14.5 | d13 | air | asphere |
| 14 | -86.38 | 1.2 | 1.77249 / 49.6 | element 8 |
| 15 | 69.98 | 2.2 | 1.69894 / 30.1 | element 9 |
| 16 | 86.43 | 6.47 | air |  |
| 17 | -27.85 | 1.5 | 1.74319 / 49.3 | element 10 |
| 18 | -4518.62 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.2482 | -1.87E-05 | -4.346E-08 | -2.257E-10 |
| 10 | 4.04329 | -6.21E-05 | -2.925E-07 | -8.844E-09 |
| 13 | -2.81235 | -8.961E-05 | 2.35E-07 | -6.17E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 54.1 | mm | 0.216 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 101.39 | mm | 0.406 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 6 is printed as 17.17 and taken as 17.37 (example 7 has
  17.51). All three focal lengths then follow within 0.02 %; as printed they are 1 % off.
- US6028716A prints the same example with the same number.
- The table was read by an AI from the text of the patent and traced before it was taken.
