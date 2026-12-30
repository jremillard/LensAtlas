# Zoom lens, 15 elements, 29 to 100.99 mm, f/3.52 to 8.2

- lens: US5691851A/example-42
- source: US5691851A
- example: Example 42 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.99
- f_number: 3.52 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and 1 aspheric
surface. The focal length is 29 to 100.99 mm at f/3.52 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.52 | 36.75 | 8.61 | 1.8 | 4.16 | 13.36 | 7.058737 |
| 2 | 51.68 | not given | not given | 5.52 | 6.04 | 3.18 | 6.4 | 24.97733 |
| 3 | 100.99 | 8.2 | 12.1 | 1.29 | 12.38 | 0.81 | 1.23 | 56.89598 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -237.63 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 33.35 | 1.72 | air |  |
| 3 | 64.78 | 1.2 | 1.71299 / 53.8 | element 2 |
| 4 | 26.36 | 0.56 | air |  |
| 5 | 28.91 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 72.21 | d6 | air |  |
| 7 | 37.52 | 1 | 1.80518 / 25.4 | element 4 |
| 8 | 17.7 | 2.8 | 1.51633 / 64.2 | element 5 |
| 9 | -502.1 | 0.2 | air |  |
| 10 | 22.01 | 2.7 | 1.60311 / 60.7 | element 6 |
| 11 | -68.45 | d11 | air |  |
| 12 | -24.97 | 1 | 1.71999 / 50.3 | element 7 |
| 13 | 16.77 | 2.5 | 1.68893 / 31.1 | element 8 |
| 14 | -86.83 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | -65.07 | 0.8 | 1.48749 / 70.2 | element 9 |
| 17 | 20.49 | 2.23 | 1.834 / 37.2 | element 10 |
| 18 | -50.9 | 0.2 | air |  |
| 19 | 81.08 | 1.1 | 1.84665 / 23.8 | element 11 |
| 20 | 13.78 | 4.66 | 1.58312 / 59.4 | element 12 |
| 21 | -30.25 | d21 | air | asphere |
| 22 | -44.8 | 3 | 1.84665 / 23.8 | element 13 |
| 23 | -22.73 | 0.2 | air |  |
| 24 | -27.73 | 1.3 | 1.804 / 46.6 | element 14 |
| 25 | -118.33 | 3.8 | air |  |
| 26 | -21.19 | 1.5 | 1.77249 / 49.6 | element 15 |
| 27 | -1377.12 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 21 | -0.1196 | 2.531E-05 | 8.288E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.411 | printed | Example 42 in text.md |
| f_2 | focal length | position 2 | 51.68 | mm | 0.732 | printed | Example 42 in text.md |
| f_3 | focal length | position 3 | 100.99 | mm | 1.43 | printed | Example 42 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 21 is printed as -1.196 e+02, which gives no picture. With 10^-1 the
  light meets ten times better at the long end and three times better at the short end than with
  -1.196, so -0.1196 is used. In example 43 the same exponent is wrong in the same way.
- The middle focal length is printed as 51.68; the table gives 51.07. One of the middle spaces may
  be misprinted.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0048 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
