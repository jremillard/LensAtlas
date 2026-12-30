# Zoom lens for video cameras, 11 elements, 3.7 to 83.21 mm, f/1.65 to 3.6

- lens: US6476977B1/example-1
- source: US6476977B1
- example: Numerical example 1, in text.md
- type: zoom lens for video cameras
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 83.21
- f_number: 1.65 to 3.6
- half_field_deg: 28.4 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 3.7 to 83.21 mm at
f/1.65 to 3.6, with a half field of 28.4 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 1.65 | 28.4 | 0.7 | 20.36 | 10.17 | 3.087861 |
| 2 | 13.87 | not given | not given | 12.02 | 9.04 | 5.15 | 8.107461 |
| 3 | 83.21 | 3.6 | 1.55 | 19.26 | 1.8 | 11.66 | 1.604796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.972 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.411 | 4.5 | 1.696797 / 55.5 | element 2 |
| 3 | 593.259 | 0.15 | air |  |
| 4 | 20.927 | 2.5 | 1.772499 / 49.6 | element 3 |
| 5 | 51.789 | d5 | air |  |
| 6 | 19.005 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 4.966 | 2.82 | air |  |
| 8 | -14.156 | 0.6 | 1.834807 / 42.7 | element 5 |
| 9 | 31.325 | 0.04 | air |  |
| 10 | 8.379 | 2.6 | 1.84666 / 23.9 | element 6 |
| 11 | -19.128 | 0.31 | air |  |
| 12 | -9.376 | 0.6 | 1.804 / 46.6 | element 7 |
| 13 | 20.005 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 8.451 | 3.65 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -23.424 | 0.15 | air | asphere |
| 17 | 11.097 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 7.069 | d18 | air |  |
| 19 | 12.62 | 3 | 1.51633 / 64.1 | element 10 |
| 20 | -7.111 | 0.6 | 1.805181 / 25.4 | element 11 |
| 21 | -12.389 | 2.71 | air |  |
| 22 | infinity | 4 | 1.51633 / 64.2 | glass block |
| 23 | infinity | 0 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -4.14531 | 7.92437E-04 | -1.70529E-05 | 3.2352E-07 | 2.9557E-09 |
| 16 | -20.7521 | 1.71238E-04 | -8.68267E-06 | 3.41507E-07 | 2.96413E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0185 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 13.87 | mm | 0.0185 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 83.21 | mm | 0.0185 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** radius of surface 7 from 4.996 to 4.966. As printed, the focal lengths
  come out 0.6 to 0.9 % too long and the image moves by 0.3 mm.
- **Misprint corrected:** aspheric term B of surface 16, printed 1.1238e-04 with one digit less than
  the others. With 1.71238e-04 the image is sharp, as printed the axis rays at f/1.65 miss each
  other by 1.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
