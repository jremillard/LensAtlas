# Zoom lens, 12 elements, 18.57 to 53.49 mm, f/3.9 to 5.35

- lens: US9122044B2/example-2
- source: US9122044B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.57 to 53.49
- f_number: 3.9 to 5.35
- half_field_deg: 41.3 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 18.57 to 53.49 mm at f/3.9 to 5.35, with a
half field of 41.3 to 14.4 degrees. The table gives 3 positions.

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
| 1 | 18.57 | 3.9 | 41.3 | 1.25 | 13.07 | 6.32 | 14 | 3.701847 |
| 2 | 31.52 | 4.57 | 24.2 | 13.59 | 6.27 | 5.67 | 21.94 | 3.699716 |
| 3 | 53.49 | 5.35 | 14.4 | 26.09 | 1.5 | 6.2 | 30.5 | 3.705584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.744 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 37.8187 | 6.58 | 1.83481 / 42.73 | element 2 |
| 3 | 296.5015 | d3 | air |  |
| 4 | 124.9944 | 1 | 1.61605 / 44.22 | element 3 |
| 5 | 10.3118 | 6.3 | air |  |
| 6 | -214748.3648 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 17.9662 | 0.78 | air | asphere |
| 8 | 17.845 | 2.2 | 1.92286 / 18.9 | element 5 |
| 9 | 37.0587 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.9066 | 2.8 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -214748.3648 | 1.26 | air | asphere |
| 13 | -45.9992 | 0.71 | 1.6727 / 32.1 | element 7 |
| 14 | 13.6486 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -11.8787 | 3.81 | air |  |
| 16 | -60.6858 | 0.7 | 1.7725 / 49.6 | element 9 |
| 17 | 37.9994 | d17 | air |  |
| 18 | 26.1687 | 4 | 1.69098 / 52.95 | element 10, asphere |
| 19 | -37.472 | 1 | air | asphere |
| 20 | -37.2319 | 0.81 | 1.86985 / 41.02 | element 11 |
| 21 | 28.1637 | 2.91 | 1.51999 / 51.35 | element 12 |
| 22 | -55.202 | d22 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.7294095E-04 | -8.256403E-04 | 1.5972175E-04 | -1.3654064E-05 | -1.3147131E-08 | 5.1131495E-08 | 2.8424922E-09 |
| 7 | 0 | 4.5925205E-04 | -6.4596398E-04 | 1.0110441E-04 | -3.5237294E-06 | -7.2951097E-07 | 9.8415985E-09 | 8.6622861E-09 |
| 11 | 0 | 5.1822713E-05 | -1.7928966E-05 | 5.0025256E-05 | -8.136515E-06 | -1.8257291E-06 | 9.2380447E-07 | -1.031827E-07 |
| 12 | 0 | 1.0543595E-04 | 1.4953608E-04 | -3.1341644E-05 | 2.6620034E-05 | -5.7862017E-06 | 2.7147304E-07 | -7.6528715E-09 |
| 18 | 0 | 2.990445E-04 | -1.6447355E-04 | 4.7685221E-05 | -7.1990642E-06 | 4.7821369E-07 | -7.0083687E-08 | 2.4434743E-08 |
| 19 | 0 | 3.7579612E-04 | -1.2858181E-04 | 3.2353339E-05 | -5.5731177E-06 | 1.1541917E-06 | -1.8751492E-07 | 7.4584887E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.9589785E-11 | -1.9129804E-11 | -1.6404664E-12 | -3.0627354E-14 | -3.9737941E-15 | -9.1532184E-16 | -7.3953235E-17 |
| 7 | 6.6114284E-10 | -2.5366154E-11 | -1.1309807E-11 | -1.2151014E-12 | -1.1577556E-14 | 1.2276725E-14 | 2.0033109E-15 |
| 11 | 2.4485261E-09 | -9.8842555E-10 | 1.3106614E-11 | 3.1547325E-11 | 3.7271694E-12 | -3.3313081E-13 | -7.5200539E-14 |
| 12 | 1.9686884E-08 | -3.2779039E-10 | -4.9803502E-10 | -7.1983315E-11 | 7.3771456E-12 | 6.0592732E-12 | -8.0935524E-13 |
| 18 | -2.5285971E-09 | 3.1135956E-11 | -2.5915804E-11 | 5.8328269E-12 | -9.3790369E-14 | -3.8333527E-14 | 2.2304854E-15 |
| 19 | 7.6904217E-10 | 3.0514843E-10 | -4.847691E-11 | -2.506009E-12 | -2.2604863E-13 | 1.8385382E-13 | -1.3189289E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.5155446E-17 | 5.7751296E-18 | 6.8530249E-19 | -6.4107984E-20 |
| 7 | 1.029047E-16 | -1.7088399E-17 | -3.0811222E-18 | 2.232018E-19 |
| 11 | -1.5656797E-14 | 1.801004E-16 | 6.1160991E-16 | -4.2102553E-17 |
| 12 | -1.6013761E-14 | -1.1186185E-15 | 1.3728031E-15 | -8.4223117E-17 |
| 18 | 2.012985E-17 | -1.9021524E-18 | -9.8623991E-19 | 7.1041251E-20 |
| 19 | -7.9987896E-17 | 6.7535924E-18 | 1.4541716E-18 | -3.2721937E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.57 | mm | 0.0743 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 31.52 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.49 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
