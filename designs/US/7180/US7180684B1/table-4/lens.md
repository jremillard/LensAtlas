# Zoom lens, 8 elements, 6.66 to 18.85 mm, f/4.47 to 5.01

- lens: US7180684B1/table-4
- source: US7180684B1
- example: Table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.66 to 18.85
- f_number: 4.47 to 5.01
- half_field_deg: 30.3 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system". It has 8 elements and 4
aspheric surfaces. The focal length is 6.66 to 18.85 mm at f/4.47 to 5.01, with a half field of 30.3
to 10.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.66 | 4.47 | 30.3 | 0.35 | 14.74 | 12.68 | -0.001197 |
| 2 | 18.85 | 5.01 | 10.6 | 10.07 | 3.1 | 14.6 | 0.000181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.7982 | 0.75 | 1.80518 / 25.4 | element 1 |
| 2 | 11.0001 | 2.9 | air |  |
| 3 | infinity | 8.9 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | 15.0026 | 2.46 | 1.58809 / 60.4 | element 2, asphere |
| 6 | -19.2166 | d6 | air | asphere |
| 7 | -24.3926 | 0.58 | 1.834 / 37.2 | element 3 |
| 8 | 8.4442 | 1 | air |  |
| 9 | -23.7783 | 0.56 | 1.54814 / 45.8 | element 4 |
| 10 | 8.3462 | 1.84 | 1.84666 / 23.8 | element 5 |
| 11 | -58.4469 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 6.3023 | 3.71 | 1.84666 / 23.8 | element 6 |
| 14 | -10.2514 | 0.8 | 1.92286 / 18.9 | element 7 |
| 15 | 4.8588 | 0.1 | air |  |
| 16 | 4.3969 | 2.3 | 1.51007 / 56.2 | element 8, asphere |
| 17 | -50.7759 | d17 | air | asphere |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 1.8205941 | -1.4202532E-04 | 7.1781566E-05 | -8.6863684E-05 | 1.4145887E-05 | 9.1188743E-07 | 4.6872439E-08 | -2.5387916E-08 |
| 6 | -2.4760056 | 7.3141867E-05 | -1.4716244E-04 | 2.9762562E-05 | 1.9800893E-06 | 4.0357352E-07 | 5.8136643E-08 | -2.4487058E-08 |
| 16 | 2.2382971 | -2.2404145E-03 | 1.7562041E-03 | -5.6192401E-03 | 2.1588192E-03 | 8.6049096E-06 | -2.6483992E-04 | -7.9361455E-05 |
| 17 | 4.1685197 | -9.9917874E-04 | 2.5854806E-03 | 4.4154191E-04 | -4.078694E-04 | -6.0627627E-05 | 6.744982E-05 | 5.2708384E-05 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | -1.0398101E-08 | -1.1495803E-09 | 5.8358231E-10 |
| 6 | -5.9287218E-09 | -4.8049945E-10 | 4.4091685E-10 |
| 16 | -4.8978953E-06 | 6.6130382E-05 | -2.2273502E-05 |
| 17 | 5.3740206E-06 | -2.4370307E-05 | 5.8671554E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.66 | mm | 0.0266 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 18.85 | mm | 0.0754 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
