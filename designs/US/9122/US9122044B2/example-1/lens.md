# Zoom lens, 12 elements, 16.49 to 48.56 mm, f/3.6 to 5.59

- lens: US9122044B2/example-1
- source: US9122044B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.49 to 48.56
- f_number: 3.6 to 5.59
- half_field_deg: 44.8 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 16.49 to 48.56 mm at f/3.6 to 5.59, with a
half field of 44.8 to 16.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 16.49 | 3.6 | 44.8 | 0.7 | 14.58 | 2.2 | 2.423084 |
| 2 | 27.98 | 4.54 | 27.4 | 8.67 | 7.72 | 13.24 | 2.417327 |
| 3 | 48.56 | 5.59 | 16.1 | 22.21 | 3.4 | 25.01 | 2.424048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.2772 | 1.37 | 1.92286 / 18.9 | element 1 |
| 2 | 34.971 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 170.9704 | d3 | air |  |
| 4 | 45.0553 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 10.3764 | 6.2 | air |  |
| 6 | -74.2538 | 1.05 | 1.58254 / 59.47 | element 4, asphere |
| 7 | 24.3554 | 0.1 | air | asphere |
| 8 | 18.4578 | 2.5 | 1.94595 / 17.98 | element 5 |
| 9 | 41.9811 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 21.0609 | 3.3 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -81.0221 | 1.56 | air | asphere |
| 13 | infinity | 0.71 | 1.8 / 29.84 | element 7 |
| 14 | 13.114 | 4.5 | 1.497 / 81.54 | element 8 |
| 15 | -13.114 | 2.32 | air |  |
| 16 | -49.8789 | 1 | 1.58517 / 59.41 | element 9, asphere |
| 17 | 38.0025 | 5.2 | air | asphere |
| 18 | 48.9365 | 3.1 | 1.618 / 63.33 | element 10 |
| 19 | -26.6016 | 3.6 | air |  |
| 20 | -18.1159 | 0.8 | 1.54072 / 47.23 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 2.8 | 1.71299 / 53.87 | element 12 |
| 23 | -65.0336 | 11.95 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 4.0933323E-04 | -6.0888867E-04 | 1.4419977E-04 | -1.4619676E-05 | 8.0416169E-08 | 6.1299999E-08 | 3.1292229E-09 |
| 7 | 0 | -1.2811739E-04 | -2.6404611E-04 | 4.0381724E-05 | 5.5734993E-07 | -6.1603008E-07 | -1.5625782E-09 | 6.4187304E-09 |
| 11 | 0 | 8.4079418E-05 | -1.5884117E-04 | 5.0163675E-05 | -8.3478199E-06 | -2.0759316E-06 | 8.7628996E-07 | -1.038198E-07 |
| 12 | 0 | 4.9336044E-05 | 1.6565053E-05 | -4.7377075E-05 | 2.7376819E-05 | -6.0241034E-06 | 2.5511112E-07 | -7.2866935E-09 |
| 16 | 0 | -2.2718447E-04 | 2.5114346E-04 | -4.9965869E-05 | 1.9673561E-06 | 8.9571158E-07 | 8.1475858E-08 | -8.8732257E-09 |
| 17 | 0 | 6.8549524E-05 | 8.8501534E-05 | -6.2564615E-06 | 5.6102257E-07 | -1.6412544E-07 | 7.836793E-09 | 8.2051813E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.7635605E-10 | -4.1002904E-11 | -3.4140583E-12 | -6.609404E-14 | 2.4538915E-14 | 3.2551846E-15 | 3.5301237E-16 |
| 7 | 5.3217493E-10 | -1.9789871E-11 | -9.6388463E-12 | -1.0319722E-12 | -1.3216914E-14 | 1.0643318E-14 | 1.7477013E-15 |
| 11 | 3.9240483E-09 | -6.6439218E-10 | 5.2203771E-11 | 3.0635548E-11 | 1.2779807E-12 | -9.2825959E-13 | -1.4403526E-13 |
| 12 | 2.0274318E-08 | -1.7781414E-10 | -5.0079019E-10 | -7.4718603E-11 | 7.0374446E-12 | 5.8406459E-12 | -8.237423E-13 |
| 16 | -4.0745601E-09 | -6.4029472E-10 | -3.1160921E-11 | 1.2425429E-11 | 4.5091154E-12 | 7.7613196E-13 | 5.122776E-14 |
| 17 | 1.6270042E-09 | 1.0734148E-10 | -3.2465246E-11 | -1.3240197E-11 | -2.7277581E-12 | -2.9460504E-13 | 1.8727986E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -2.5050314E-17 | 3.1545594E-19 | -1.0455552E-19 | -1.2392007E-20 |
| 7 | 1.1109141E-16 | -1.3183865E-17 | -2.3211123E-18 | 1.1419089E-19 |
| 11 | -1.4596389E-14 | 4.0192223E-15 | 1.7353656E-15 | -2.0085297E-16 |
| 12 | -2.082741E-14 | 2.2352161E-15 | 1.2506994E-15 | -8.5927388E-17 |
| 16 | -1.5128955E-14 | -6.5219152E-15 | -9.740058E-16 | 2.4600407E-16 |
| 17 | 1.9093148E-14 | 4.9610731E-15 | 4.8546866E-16 | -2.1226761E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 27.98 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.56 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
