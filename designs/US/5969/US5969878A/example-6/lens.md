# Zoom lens, 9 elements, 5.2 to 15.19 mm, f/2.8 to 4

- lens: US5969878A/example-6
- source: US5969878A
- example: Example 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15.19
- f_number: 2.8 to 4
- half_field_deg: 33.3 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 15.19 mm at f/2.8 to 4, with a half field of 33.3 to
11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 33.3 | 16.08 | 0.47 | 1 | 5.367833 |
| 2 | 8.8 | not given | not given | 6.38 | 4 | 2.11 | 5.36901 |
| 3 | 15.19 | 4 | 11.8 | 1.6 | 14.91 | 1 | 5.374722 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.091 | 0.8 | 1.6968 / 55.46 | element 1 |
| 2 | 6.455 | 2.47 | air |  |
| 3 | 132.708 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 9.063 | 1.06 | air |  |
| 5 | 11.341 | 1.43 | 1.82027 / 29.7 | element 3, asphere |
| 6 | 43.745 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.324 | 1.57 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -49.518 | 0.1 | air |  |
| 10 | 5.529 | 1.12 | 1.744 / 44.9 | element 5 |
| 11 | 6.711 | 1.31 | air |  |
| 12 | 16.475 | 0.8 | 1.80835 / 22.62 | element 6 |
| 13 | 5.254 | 1.33 | air |  |
| 14 | -15.225 | 1.03 | 1.48749 / 70.44 | element 7 |
| 15 | -9.451 | 0.1 | air |  |
| 16 | 10.33 | 1.41 | 1.48749 / 70.44 | element 8 |
| 17 | -1127.04 | d17 | air |  |
| 18 | 24.171 | 1.23 | 1.48749 / 70.44 | element 9 |
| 19 | -35.417 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 | plate |
| 21 | infinity | 1.1 | 1.54072 / 47.2 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.89517 | 1.18073E-04 | -6.5843E-06 | 4.00323E-07 | -8.35432E-09 |
| 8 | -0.68465 | -1.158357E-05 | -3.32933E-05 | 4.15334E-06 | -1.82058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.0208 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.0352 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 15.19 | mm | 0.0608 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d6 at the short end is printed as 15.08 and taken as 16.08; then the focal
  length follows and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
