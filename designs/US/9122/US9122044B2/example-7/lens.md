# Zoom lens, 12 elements, 18.48 to 53.21 mm, f/3.63 to 5.28

- lens: US9122044B2/example-7
- source: US9122044B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.48 to 53.21
- f_number: 3.63 to 5.28
- half_field_deg: 41.4 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 18.48 to 53.21 mm at f/3.63 to 5.28, with a
half field of 41.4 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.48 | 3.63 | 41.4 | 1.43 | 15.13 | 3.8 | 16.39 | 2.401516 |
| 2 | 31.36 | 4.4 | 24.5 | 13.33 | 7.07 | 3.92 | 24 | 2.399746 |
| 3 | 53.21 | 5.28 | 14.7 | 25.41 | 1.29 | 4.49 | 32.84 | 2.39304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.7063 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 34.9993 | 5.85 | 1.83481 / 42.73 | element 2 |
| 3 | 179.803 | d3 | air |  |
| 4 | 127.8226 | 1 | 1.82001 / 44.65 | element 3 |
| 5 | 10.7854 | 4.5 | air |  |
| 6 | -64.9977 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 65.1844 | 1 | air | asphere |
| 8 | 19.9804 | 2.3 | 1.92286 / 18.9 | element 5 |
| 9 | 42.4419 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.1987 | 2.4 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 52.8491 | 1.96 | air | asphere |
| 13 | -443.6745 | 0.71 | 1.67998 / 33.13 | element 7 |
| 14 | 12.2454 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -12.7839 | 2.58 | air |  |
| 16 | -28.8037 | 1 | 1.51999 / 51.25 | element 9, asphere |
| 17 | 38.0006 | d17 | air | asphere |
| 18 | 53.32 | 2.7 | 1.73832 / 53.78 | element 10 |
| 19 | -26.0258 | 3.95 | air |  |
| 20 | -20.3176 | 0.81 | 1.92001 / 34.6 | element 11 |
| 21 | 53.6044 | 3.85 | 1.61734 / 36.45 | element 12 |
| 22 | -24.2759 | d22 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.0102082E-03 | -3.8925726E-04 | 1.2242424E-04 | -1.4420423E-05 | 5.2890661E-08 | 5.360819E-08 | 2.893586E-09 |
| 7 | 0 | 5.9068622E-04 | -1.3371027E-04 | 4.2667732E-05 | -2.0918726E-06 | -7.2749768E-07 | 9.2487643E-09 | 8.643618E-09 |
| 11 | 0 | 1.159714E-04 | 1.5094353E-05 | 4.8507159E-05 | -7.6777603E-06 | -1.7741517E-06 | 9.2533886E-07 | -1.0316583E-07 |
| 12 | 0 | 1.1846115E-04 | 2.2652795E-04 | -4.6507331E-05 | 2.8974155E-05 | -5.7686199E-06 | 2.7110847E-07 | -7.5435378E-09 |
| 16 | 0 | 1.5672338E-04 | 1.7982567E-04 | -2.1396448E-05 | 6.4438589E-07 | 5.173676E-08 | 6.6173734E-10 | -8.8196652E-11 |
| 17 | 0 | 3.2886829E-04 | 1.2160685E-04 | -1.6799742E-05 | 8.9692807E-07 | -8.2833912E-09 | -3.8091247E-10 | 3.3988845E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.9024327E-11 | -1.9222493E-11 | -1.6371819E-12 | -3.3744816E-14 | -3.9918186E-15 | -9.220837E-16 | -7.6456981E-17 |
| 7 | 6.601375E-10 | -2.5518961E-11 | -1.1351563E-11 | -1.2245805E-12 | -1.3060011E-14 | 1.2101578E-14 | 1.9910429E-15 |
| 11 | 2.4425655E-09 | -9.8915775E-10 | 1.3258136E-11 | 3.1493627E-11 | 3.7348759E-12 | -3.3457532E-13 | -7.6631282E-14 |
| 12 | 1.9722018E-08 | -3.2058152E-10 | -4.9620276E-10 | -7.1900725E-11 | 7.3126802E-12 | 6.058009E-12 | -8.06183E-13 |
| 16 | -1.9259506E-11 | -3.3698957E-12 | -6.5545028E-13 | -1.2133449E-13 | -4.6616864E-16 | -3.409983E-15 | 1.501791E-15 |
| 17 | -1.0650145E-13 | -6.1680856E-13 | -2.5410793E-13 | -5.7645703E-14 | -1.9343637E-14 | -2.0193048E-15 | -1.0909838E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6254095E-17 | 5.6025146E-18 | 6.4357006E-19 | -6.7701311E-20 |
| 7 | 1.0135713E-16 | -1.7224317E-17 | -3.0595914E-18 | 2.2932596E-19 |
| 11 | -1.5162698E-14 | 2.1742355E-16 | 5.9785644E-16 | -4.2111975E-17 |
| 12 | -1.7700611E-14 | -1.1351374E-15 | 1.3699774E-15 | -8.326506E-17 |
| 16 | 8.6804356E-16 | 1.2102591E-16 | -7.9687743E-18 | 8.9949014E-18 |
| 17 | 2.7501121E-16 | 1.3604993E-16 | 5.0560153E-18 | -3.969518E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.48 | mm | 0.0739 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 31.36 | mm | 0.125 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 53.21 | mm | 0.213 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
