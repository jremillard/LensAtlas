# Wide-angle lens, 19 elements, -4.47 mm, f/2.51

- lens: US10101641B2/example-1
- source: US10101641B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.47
- f_number: 2.51
- half_field_deg: 65.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens, projection display device, and
imaging apparatus". It has 19 elements and 6 aspheric surfaces. The focal length is -4.47 mm at
f/2.51, with a half field of 65.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.6473 | 2.2663 | 1.6935 / 53.18 | element 1, asphere |
| 2 | 9.1471 | 12.1164 | air | asphere |
| 3 | -31.3855 | 1.4168 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 28.5427 | 11.0669 | air | asphere |
| 5 | -11.5837 | 4.0228 | 1.8515 / 40.78 | element 3 |
| 6 | -14.1907 | 0.2266 | air |  |
| 7 | 26.1012 | 4.1199 | 1.8515 / 40.78 | element 4 |
| 8 | -39.3966 | 2.3919 | air |  |
| 9 | -26.3672 | 0.809 | 1.89286 / 20.36 | element 5 |
| 10 | -42.4239 | 10.0949 | air |  |
| 11 | -130.4109 | 3.7052 | 1.497 / 81.54 | element 6 |
| 12 | -10.8701 | 0.7994 | 1.85478 / 24.8 | element 7 |
| 13 | -16.7081 | 2.3929 | air |  |
| 14 | 29.6286 | 5.392 | 1.497 / 81.54 | element 8 |
| 15 | -14.8446 | 0.917 | 1.85478 / 24.8 | element 9 |
| 16 | -383.4778 | 13.2031 | air |  |
| 17 | 68.7066 | 5.4422 | 1.6935 / 53.18 | element 10, asphere |
| 18 | -22.565 | 24.414 | air | asphere |
| 19 | 172.1176 | 5.4189 | 1.85478 / 24.8 | element 11 |
| 20 | -48.9826 | 38.0764 | air |  |
| 21 | -40.0453 | 1.0256 | 1.51633 / 64.14 | element 12 |
| 22 | 458.7553 | 4.2843 | air |  |
| 23 | -53.4461 | 1.5756 | 1.85478 / 24.8 | element 13 |
| 24 | -31.7531 | 25.9106 | air |  |
| 25 | 22.9231 | 3.244 | 1.59522 / 67.73 | element 14 |
| 26 | 800.8242 | 6.0807 | air |  |
| 27 | 15.1415 | 0.8276 | 1.51742 / 52.43 | element 15 |
| 28 | 12.5991 | 10.1872 | air |  |
| 29 | -17.4861 | 0.7915 | 1.85478 / 24.8 | element 16 |
| 30 | 56.7446 | 3.2223 | 1.497 / 81.54 | element 17 |
| 31 | -19.8211 | 13.5943 | air |  |
| 32 | 89.4278 | 4.7268 | 1.497 / 81.54 | element 18 |
| 33 | -40.5134 | 0.2266 | air |  |
| 34 | 85.528 | 2.6501 | 1.89286 / 20.36 | element 19 |
| 35 | -229.9919 | 12.2946 | air |  |
| 36 | infinity | 49.9717 | 1.51633 / 64.14 |  |
| 37 | infinity | -0.011267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.0000086 | 5.0192936E-04 | 1.38132597E-05 | -1.74931716E-06 | 4.50689237E-08 | 1.14607389E-09 | -5.76238352E-11 | 3.61174201E-13 |
| 2 | -1.831385527 | 1.53977332E-03 | -1.68047369E-04 | 6.69260792E-05 | -1.13366374E-05 | 1.33469044E-06 | -1.11950685E-07 | 6.69024627E-09 |
| 3 | -2.95464309 | 1.02172065E-03 | 1.05704085E-05 | 2.4547939E-07 | -5.04698448E-08 | -3.54716715E-09 | -2.00692763E-10 | -2.1817789E-11 |
| 4 | -3.93015082 | 8.74365482E-04 | 2.26749731E-04 | -8.54358372E-07 | 3.21228247E-07 | 3.42075492E-08 | 2.31646985E-09 | 3.28387849E-10 |
| 17 | -15.9999967 | -1.95546323E-04 | 1.16584588E-04 | -1.3930629E-05 | 1.57100873E-06 | -3.72222158E-07 | 5.22467014E-08 | -3.5217221E-09 |
| 18 | -10.24369329 | -4.88499062E-04 | 1.42742966E-04 | -5.79983875E-06 | -9.12083965E-07 | 1.20287408E-07 | -7.86787342E-09 | 5.17308199E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.98519587E-14 | -2.73500472E-16 | -7.5312433E-18 | -1.75977015E-18 | -2.60764177E-20 | -1.27604915E-21 | 1.78392429E-22 |
| 2 | -2.95032046E-10 | 9.35099271E-12 | -2.11795922E-13 | 3.57366986E-15 | -5.48263535E-19 | 4.4435133E-18 | -1.13228929E-18 |
| 3 | 1.61236862E-12 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 4.55020378E-11 | 3.34910326E-12 | 2.08831868E-13 | -4.71267496E-14 | 2.32649081E-15 | -4.3412297E-17 | 4.79710082E-19 |
| 17 | 6.26440075E-11 | 8.49381154E-14 | 9.90287078E-16 | 1.87937473E-15 | -1.19028837E-16 | 3.07675073E-18 | 1.56365692E-19 |
| 18 | -2.27548921E-11 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
