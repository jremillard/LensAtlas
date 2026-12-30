# Zoom lens, 7 elements, 7.06 to 20.1 mm, f/1.96 to 3.6

- lens: US7626768B2/table-18
- source: US7626768B2
- example: Table 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.06 to 20.1
- f_number: 1.96 to 3.6
- half_field_deg: 33.7 to 12.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 5 aspheric surfaces. The focal length is 7.06 to 20.1 mm at f/1.96 to 3.6, with a
half field of 33.7 to 12.54 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.06 | 1.96 | 33.705 | 13.77 | 7.59 | 0.79 | 0.495494 |
| 2 | 11.92 | 2.59 | 20.71 | 6.15 | 8.07 | 4.28 | 0.487629 |
| 3 | 20.1 | 3.6 | 12.535 | 1.15 | 12.02 | 6.5 | 0.486989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.729 | 0.72 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 6.464 | 3.52 | air | asphere |
| 3 | 11.169 | 1.67 | 1.84666 / 23.78 | element 2 |
| 4 | 42.179 | 1.39 | air |  |
| 5 | -11.183 | 0.6 | 1.713 / 53.93 | element 3 |
| 6 | -218.787 | d6 | air |  |
| 7 | 6.828 | 2.63 | 1.56907 / 71.3 | element 4, asphere |
| 8 | -17.616 | 1 | air | asphere |
| 9 | 10.138 | 0.67 | 1.92286 / 20.88 | element 5 |
| 10 | 5.946 | 2.28 | air |  |
| 11 | -32.449 | 1.37 | 1.5168 / 64.2 | element 6 |
| 12 | -8.425 | d12 | air |  |
| 13 | -12.285 | 0.8 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -23.623 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.78485E-04 | -2.71492E-05 | 8.50633E-07 | -1.21986E-08 | 7.2001E-11 |
| 2 | 0 | 2.48666E-04 | -2.59409E-05 | -1.25078E-07 | 2.89371E-08 | -5.65562E-10 |
| 7 | 0 | -3.98997E-04 | -8.90933E-07 | -2.60573E-08 | -9.58774E-10 | 0 |
| 8 | 0 | 4.76749E-04 | -2.35319E-06 | 5.30018E-08 | 0 | 0 |
| 13 | 0 | 1.22023E-04 | -3.67055E-05 | 5.84669E-06 | -3.87348E-07 | 9.48144E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.06 | mm | 0.0282 | printed | lens table of Table 18 in text.md |
| f_2 | focal length | position 2 | 11.92 | mm | 0.0477 | printed | lens table of Table 18 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | lens table of Table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
