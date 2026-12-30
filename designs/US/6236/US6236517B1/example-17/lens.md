# Zoom lens, 10 elements, 28.87 to 100.85 mm, f/4 to 8.76

- lens: US6236517B1/example-17
- source: US6236517B1
- example: Example 17 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.87 to 100.85
- f_number: 4 to 8.76
- half_field_deg: 36.85 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.87 to 100.85 mm at f/4 to 8.76, with a half field of 36.85 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.87 | 4 | 36.85 | 1.93 | 8.8 | 1.65 | 0.73 | 12.3 | 6.243344 |
| 2 | 54 | not given | not given | 2.03 | 5.94 | 4.4 | 3.16 | 6.16 | 27.71251 |
| 3 | 100.85 | 8.76 | 12.1 | 3.45 | 0.89 | 5.54 | 5 | 4.32 | 59.42853 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.9 | 2.4 | 1.84665 / 23.8 | element 1 |
| 2 | -245.18 | d2 | air |  |
| 3 | -53 | 1.2 | 1.69679 / 55.5 | element 2 |
| 4 | 23.65 | d4 | air | asphere |
| 5 | 15.02 | 1.2 | 1.84665 / 23.8 | element 3 |
| 6 | 15.55 | 3.5 | 1.58913 / 61.2 | element 4 |
| 7 | -22.14 | 1 | 1.84665 / 23.8 | element 5 |
| 8 | -51.78 | d8 | air |  |
| 9 | infinity | 3.59 | air |  |
| 10 | -20.71 | 1.2 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -86.49 | d11 | air |  |
| 12 | infinity | 2.8 | air | stop |
| 13 | 3202.97 | 4.6 | 1.78589 / 44.2 | element 7 |
| 14 | -15.18 | d14 | air | asphere |
| 15 | -26.57 | 1.2 | 1.77249 / 49.6 | element 8 |
| 16 | 74.12 | 2.2 | 1.80518 / 25.4 | element 9 |
| 17 | 266.07 | 2.01 | air |  |
| 18 | -64.2 | 1.5 | 1.69679 / 55.5 | element 10 |
| 19 | -13681.8 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.2393 | -1.146E-05 | -2.167E-08 | -2.879E-10 |
| 10 | 4.558 | -5.356E-05 | -2.028E-07 | -2.128E-09 |
| 14 | -2.794 | -8.249E-05 | 1.65E-07 | -2.114E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.87 | mm | 0.115 | printed | Example 17 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | Example 17 in text.md |
| f_3 | focal length | position 3 | 100.85 | mm | 0.403 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: D1 is printed as 24.0 and taken as 2.40; then all focal lengths follow within
  0.1 %.
- Misprint corrected: C (A6) of surface 4 is printed as +2.167 x 10^-8 and taken with a minus sign,
  as in examples 6 and 7. The light is then twice as sharp.
- C (A6) of surface 10 is printed as "22.028 x 10^-7" and read as -2.028 x 10^-7; example 6 has
  -2.925 x 10^-7. C of surface 14 is printed without its power of ten; 10^-7 is taken, as in example
  6.
- The table was read by an AI from the text of the patent and traced before it was taken.
