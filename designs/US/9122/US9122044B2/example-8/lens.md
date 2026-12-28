# Zoom lens, 13 elements, 16.57 to 47.73 mm, f/3.64 to 5.65

- lens: US9122044B2/example-8
- source: US9122044B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.57 to 47.73
- f_number: 3.64 to 5.65
- half_field_deg: 44.5 to 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 16.57 to 47.73 mm at f/3.64 to 5.65, with a
half field of 44.5 to 16.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d24 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 16.57 | 3.64 | 44.5 | 0.7 | 15.24 | 12.8 | 2.262804 |
| 2 | 28.13 | 4.54 | 27.1 | 11.51 | 7.79 | 22 | 2.263931 |
| 3 | 47.73 | 5.65 | 16.4 | 23.8 | 2.9 | 33.29 | 2.25063 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.0149 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 34.9996 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 151.8386 | d3 | air |  |
| 4 | 43.7604 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 9.6365 | 4.7 | air |  |
| 6 | -209.1411 | 1.05 | 1.58313 / 59.46 | element 4, asphere |
| 7 | 20.5152 | 0.88 | air | asphere |
| 8 | 15.926 | 2.15 | 1.92286 / 18.9 | element 5 |
| 9 | 31.3336 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.1709 | 2.46 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 128.7404 | 1.64 | air | asphere |
| 13 | -214748.3648 | 0.71 | 1.77995 / 31.48 | element 7 |
| 14 | 12.184 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -13.3402 | 2.2 | air |  |
| 16 | -44.3976 | 1 | 1.58313 / 59.46 | element 9, asphere |
| 17 | 39.0313 | 4.02 | air | asphere |
| 18 | 37.8359 | 2.9 | 1.53965 / 60.82 | element 10 |
| 19 | -21.6162 | 5 | air |  |
| 20 | -15.1175 | 0.81 | 1.7161 / 43.55 | element 11 |
| 21 | 75.007 | 4.1 | 1.52 / 58.56 | element 12 |
| 22 | -20.6436 | 0.2 | air |  |
| 23 | -94.8063 | 2 | 1.51999 / 56.21 | element 13 |
| 24 | -83.5125 | d24 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.2452752E-04 | -4.8873191E-04 | 1.2862581E-04 | -1.4324746E-05 | 4.8784457E-08 | 5.341751E-08 | 2.8895148E-09 |
| 7 | 0 | 1.5366035E-04 | -1.8088152E-04 | 4.3214309E-05 | -1.9266272E-06 | -7.1846652E-07 | 9.5030085E-09 | 8.6481764E-09 |
| 11 | 0 | 1.2494728E-04 | -2.5527208E-05 | 4.7890512E-05 | -7.7172427E-06 | -1.7754876E-06 | 9.2528931E-07 | -1.031735E-07 |
| 12 | 0 | 1.2074581E-04 | 1.8003536E-04 | -5.00677E-05 | 2.8911987E-05 | -5.7687809E-06 | 2.7114351E-07 | -7.5351942E-09 |
| 16 | 0 | -1.3186641E-04 | 1.8548474E-04 | -1.7810601E-05 | 5.447416E-07 | 4.9197805E-08 | 8.1374396E-10 | -5.4563762E-11 |
| 17 | 0 | 3.0903026E-05 | 1.4666171E-04 | -1.7299739E-05 | 1.0676434E-06 | -3.5986383E-09 | -3.6845195E-10 | -8.4476164E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.9019329E-11 | -1.9213403E-11 | -1.6360962E-12 | -3.3615399E-14 | -3.9807076E-15 | -9.1993645E-16 | -7.6107784E-17 |
| 7 | 6.6012467E-10 | -2.5528997E-11 | -1.1352658E-11 | -1.2247229E-12 | -1.3084827E-14 | 1.2099197E-14 | 1.9903804E-15 |
| 11 | 2.4407827E-09 | -9.8946242E-10 | 1.3198785E-11 | 3.1483643E-11 | 3.7339326E-12 | -3.3451804E-13 | -7.6533893E-14 |
| 12 | 1.9724383E-08 | -3.2003291E-10 | -4.9611147E-10 | -7.1884318E-11 | 7.3144966E-12 | 6.0587177E-12 | -8.0616146E-13 |
| 16 | -1.4191267E-11 | -2.6684659E-12 | -5.8478515E-13 | -1.1453763E-13 | 1.5339778E-16 | -3.283744E-15 | 1.5656868E-15 |
| 17 | -2.3626347E-12 | -1.0118215E-12 | -3.2081904E-13 | -6.6576198E-14 | -2.0867114E-14 | -2.0580491E-15 | -1.0693552E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6198421E-17 | 5.5943509E-18 | 6.4042315E-19 | -6.8180635E-20 |
| 7 | 1.0146787E-16 | -1.7186665E-17 | -3.0521643E-18 | 2.3150986E-19 |
| 11 | -1.5121567E-14 | 2.2017973E-16 | 5.990748E-16 | -4.2063456E-17 |
| 12 | -1.7708523E-14 | -1.1378361E-15 | 1.3703716E-15 | -8.3309631E-17 |
| 16 | 5.4728767E-16 | 8.6070468E-17 | -9.216128E-18 | 8.3521807E-18 |
| 17 | 3.0115515E-16 | 1.6181232E-16 | 6.4868708E-18 | -3.2698848E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.57 | mm | 0.0663 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 28.13 | mm | 0.113 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 47.73 | mm | 0.191 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
