# Lens with several focus positions, 13 elements, 12.364 to 12.281 mm, f/2.88

- lens: US11350019B2/example-11
- source: US11350019B2
- example: Example 11, TABLE-US-00031 in text.md
- type: lens with several focus positions
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12.364 to 12.281
- f_number: 2.88
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by FUJIFILM Corporation from the patent "Lens device". It has 13
elements and 4 aspheric surfaces. The focal length is 12.364 to 12.281 mm at f/2.88, with a half
field of 50.7 degrees. The table gives 2 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d18 |
|---|---|---|---|---|---|
| 1 | 12.364 | 2.88 | 50.7 | 3 | 2.5 |
| 2 | 12.281 | 2.88 | 50.7 | 2.85 | 2.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.0015 | 1.5 | 1.53996 / 59.46 | element 1 |
| 2 | 12.9998 | 3 | air |  |
| 3 | 39.99938 | 1.5 | 1.61881 / 63.85 | element 2, asphere |
| 4 | 12.49994 | 5 | air | asphere |
| 5 | infinity | 1.5 | 1.43875 / 94.66 | element 3 |
| 6 | 20.12053 | 6.483 | air |  |
| 7 | 27.51761 | 5.01 | 1.883 / 40.76 | element 4 |
| 8 | -15.72989 | 1 | 1.6727 / 32.1 | element 5 |
| 9 | 1000.36013 | 4 | air |  |
| 10 | infinity | 1.8 | air | stop |
| 11 | -19.96358 | 1 | 1.51742 / 52.43 | element 6 |
| 12 | -33.90803 | 1 | air |  |
| 13 | 23.83832 | 1.01 | 1.804 / 46.58 | element 7 |
| 14 | 8.72066 | 4 | 1.59522 / 67.73 | element 8 |
| 15 | -56.64476 | d15 | air |  |
| 16 | 23.74193 | 1.21 | 1.72916 / 54.68 | element 9 |
| 17 | 11.62703 | 5.5 | 1.59522 / 67.73 | element 10 |
| 18 | -16.42237 | d18 | air |  |
| 19 | -8.28968 | 1.9 | 1.4971 / 81.56 | element 11, asphere |
| 20 | -8.87568 | 0.1 | air | asphere |
| 21 | -56.90339 | 1.26 | 1.91082 / 35.25 | element 12 |
| 22 | 19.99991 | 5.75 | 1.497 / 81.54 | element 13 |
| 23 | -39.05649 | 10.111 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.3230605E-03 | 1.2541413E-04 | -1.3201372E-06 | -1.9739244E-06 | -3.420091E-08 | 4.7416691E-09 | 5.4888531E-10 |
| 4 | 0 | 9.2035101E-04 | 4.6369478E-04 | -9.4603622E-05 | 1.2954932E-05 | -7.4907824E-07 | -5.4318637E-08 | 4.2259628E-10 |
| 19 | 0 | -4.6263089E-04 | 6.1996285E-04 | -1.138522E-04 | -4.1079547E-06 | 2.0108284E-05 | -4.9798769E-06 | -3.6734977E-08 |
| 20 | 0 | -2.9974358E-04 | 6.820169E-04 | -1.9487076E-04 | 8.6388187E-05 | -2.5115185E-05 | 4.1720939E-06 | 5.5818806E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.3458225E-11 | 6.3498957E-13 | -8.7832635E-14 | -1.5775151E-14 | -1.4908716E-15 | -8.3946085E-17 | -1.2724823E-18 |
| 4 | 2.2710119E-10 | 3.6953308E-11 | 2.8135545E-12 | 1.5961702E-13 | -5.9593045E-15 | -2.1578931E-15 | -4.0540339E-16 |
| 19 | 1.990191E-07 | -2.0516528E-08 | -2.7308354E-09 | 5.3072158E-10 | 4.9891057E-12 | -5.3603026E-12 | 1.976659E-13 |
| 20 | -3.7664301E-07 | 3.7236667E-08 | 8.3672455E-09 | -1.7741678E-09 | -3.7469387E-11 | 2.9833973E-11 | -9.952792E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 5.2897063E-19 | 7.3748167E-20 | 4.6750444E-21 | -4.8191017E-22 |
| 4 | -2.6211101E-17 | -1.2155642E-18 | -1.0499362E-19 | 6.6203601E-20 |
| 19 | 2.2776507E-14 | -1.5951395E-15 | -5.9797942E-17 | 6.9173431E-18 |
| 20 | -2.2692254E-13 | 1.3684694E-14 | 6.8636161E-16 | -5.3914226E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.364 | mm | 0.0495 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 12.281 | mm | 0.0491 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
