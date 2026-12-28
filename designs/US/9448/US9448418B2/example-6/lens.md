# Zoom lens, 12 elements, 16.54 to 47.65 mm, f/3.66 to 5.66

- lens: US9448418B2/example-6
- source: US9448418B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.54 to 47.65
- f_number: 3.66 to 5.66
- half_field_deg: 44.5 to 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 16.54 to 47.65 mm at f/3.66 to 5.66, with a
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 16.54 | 3.66 | 44.5 | 0.7 | 15.3 | 13.14 | 2.400974 |
| 2 | 28.08 | 4.54 | 27.1 | 11.33 | 7.79 | 22.38 | 2.399352 |
| 3 | 47.65 | 5.66 | 16.4 | 23.73 | 2.9 | 33.64 | 2.390188 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.5324 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 34.9993 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 155.991 | d3 | air |  |
| 4 | 44.3577 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 9.703 | 5 | air |  |
| 6 | -147.2748 | 1.05 | 1.58313 / 59.46 | element 4, asphere |
| 7 | 21.7377 | 0.82 | air | asphere |
| 8 | 16.6255 | 2.15 | 1.92286 / 18.9 | element 5 |
| 9 | 33.771 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.0054 | 2.57 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 158.5112 | 1.1 | air | asphere |
| 13 | 214748.3648 | 1.51 | 1.79826 / 32.02 | element 7 |
| 14 | 12.0001 | 4.37 | 1.497 / 81.54 | element 8 |
| 15 | -13.0182 | 2.65 | air |  |
| 16 | -41.5811 | 1 | 1.58313 / 59.46 | element 9, asphere |
| 17 | 38 | 4.26 | air | asphere |
| 18 | 36.658 | 2.9 | 1.52 / 62.41 | element 10 |
| 19 | -21.9682 | 5 | air |  |
| 20 | -15.2743 | 0.81 | 1.68546 / 42.57 | element 11 |
| 21 | 81.871 | 4.1 | 1.51999 / 58.79 | element 12 |
| 22 | -21.4844 | d22 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.4492437E-04 | -4.9211126E-04 | 1.28664E-04 | -1.4318504E-05 | 4.8889306E-08 | 5.341809E-08 | 2.8895027E-09 |
| 7 | 0 | 1.7246551E-04 | -1.8650623E-04 | 4.3309989E-05 | -1.9258444E-06 | -7.1843171E-07 | 9.5043479E-09 | 8.6482099E-09 |
| 11 | 0 | 1.2175282E-04 | -2.8127187E-05 | 4.7953381E-05 | -7.7133192E-06 | -1.7754028E-06 | 9.2529064E-07 | -1.0317348E-07 |
| 12 | 0 | 1.1730716E-04 | 1.8116281E-04 | -5.0105691E-05 | 2.8908762E-05 | -5.7688507E-06 | 2.7114249E-07 | -7.5352016E-09 |
| 16 | 0 | -1.1556655E-04 | 1.8030445E-04 | -1.7745478E-05 | 5.4873226E-07 | 4.9263479E-08 | 8.1453583E-10 | -5.4529042E-11 |
| 17 | 0 | 4.437444E-05 | 1.4454044E-04 | -1.7475468E-05 | 1.0616632E-06 | -3.6965003E-09 | -3.6976883E-10 | -8.5041595E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.9019687E-11 | -1.9213397E-11 | -1.6360946E-12 | -3.3615204E-14 | -3.9806794E-15 | -9.1991966E-16 | -7.6108531E-17 |
| 7 | 6.6012542E-10 | -2.5528967E-11 | -1.1352655E-11 | -1.2247232E-12 | -1.3084852E-14 | 1.2099184E-14 | 1.9903781E-15 |
| 11 | 2.4407837E-09 | -9.8946205E-10 | 1.319888E-11 | 3.1483667E-11 | 3.7339371E-12 | -3.3451749E-13 | -7.6533568E-14 |
| 12 | 1.9724382E-08 | -3.2003289E-10 | -4.9611152E-10 | -7.1884317E-11 | 7.3144964E-12 | 6.058716E-12 | -8.0616185E-13 |
| 16 | -1.4184544E-11 | -2.6673531E-12 | -5.846451E-13 | -1.1450158E-13 | 1.3723646E-16 | -3.2692618E-15 | 1.5654725E-15 |
| 17 | -2.3727146E-12 | -1.0137866E-12 | -3.2115813E-13 | -6.6629968E-14 | -2.0880463E-14 | -2.0629033E-15 | -1.0696992E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6198231E-17 | 5.5944131E-18 | 6.4042806E-19 | -6.8181013E-20 |
| 7 | 1.01467E-16 | -1.7186752E-17 | -3.0521538E-18 | 2.3151638E-19 |
| 11 | -1.5121485E-14 | 2.2019003E-16 | 5.9907996E-16 | -4.2063568E-17 |
| 12 | -1.7708625E-14 | -1.1378451E-15 | 1.3703819E-15 | -8.3309469E-17 |
| 16 | 5.4625675E-16 | 8.6035671E-17 | -9.2342149E-18 | 8.3590777E-18 |
| 17 | 3.0037479E-16 | 1.6183307E-16 | 6.5001418E-18 | -3.2643844E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.54 | mm | 0.0662 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 28.08 | mm | 0.112 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 47.65 | mm | 0.191 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
