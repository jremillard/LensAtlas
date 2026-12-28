# Wide-angle lens, 8 elements, 2.42 mm, f/2.3

- lens: US9927607B2/example-2
- source: US9927607B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 8 elements and 8 aspheric surfaces. The focal length is 2.42 mm at f/2.3, with a half field of
56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.6576 | 1.8313 | 1.95375 / 32.32 | element 1 |
| 2 | 4.0233 | 1.9015 | air |  |
| 3 | -1765.9132 | 1.5699 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.2882 | 1.6848 | air | asphere |
| 5 | -160.5424 | 2.7174 | 1.6336 / 23.61 | element 3, asphere |
| 6 | -6.3457 | 1.7395 | air | asphere |
| 7 | infinity | 0.5433 | air | stop |
| 8 | -19.9943 | 1.2319 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -8.4595 | 0.2324 | air | asphere |
| 10 | 8.5291 | 1.7719 | 1.618 / 63.33 | element 5 |
| 11 | -3.2798 | 0.5146 | 1.69895 / 30.05 | element 6 |
| 12 | -27.5993 | 0.1377 | air |  |
| 13 | 4.8813 | 1.9017 | 1.53112 / 55.3 | element 7, asphere |
| 14 | -3.5705 | 0.1815 | air | asphere |
| 15 | -4.2989 | 0.809 | 1.85478 / 24.8 | element 8 |
| 16 | -31.9447 | 3.3881 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 179933.02 | -1.0577151E-17 | 1.612332E-02 | -1.8652437E-03 | -1.0440318E-03 | -1.5408657E-04 | 2.1560955E-04 | 2.3301527E-05 |
| 4 | 0.0061916 | 1.1052485E-17 | 2.4450859E-02 | -9.3934206E-03 | 7.2025845E-03 | 3.0775012E-07 | -2.9878652E-03 | -1.5600473E-04 |
| 5 | -27259.61 | -2.3913029E-19 | -9.0073904E-04 | 2.6305782E-04 | 8.2984596E-04 | -1.6546576E-04 | -5.1415117E-04 | 6.9471799E-05 |
| 6 | -0.095102 | 2.8887078E-19 | 7.6785719E-04 | 3.4686428E-04 | -7.2769231E-04 | 2.7047928E-05 | 5.8189151E-04 | -5.6175957E-05 |
| 8 | -494.9761 | 9.0780078E-17 | -1.1267471E-02 | 2.6967097E-03 | 2.8464292E-05 | -1.0225101E-03 | 1.1198734E-03 | -2.4153236E-04 |
| 9 | 13.312509 | -4.612172E-19 | -4.2826165E-03 | -7.9833785E-04 | 6.1607367E-04 | -1.1627196E-04 | -2.4320079E-05 | -7.0448035E-06 |
| 13 | -0.36166594 | 1.2927299E-19 | -3.6786351E-03 | -9.8263601E-04 | 1.677285E-03 | 3.3749287E-04 | -6.8159287E-04 | -1.629647E-04 |
| 14 | -0.04191714 | -8.3966742E-19 | 6.1338861E-03 | 2.8253235E-03 | -1.5417901E-03 | -5.5266857E-04 | 4.0458083E-04 | 3.5583667E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.2513222E-05 | -2.045608E-06 | 3.6229728E-06 | 1.4215551E-07 | -2.8690334E-07 | -5.9903014E-09 | 1.4278691E-08 |
| 4 | 9.0529904E-04 | 5.5198627E-05 | -1.6934585E-04 | -8.1787896E-06 | 1.7794041E-05 | 7.1783081E-07 | -1.008977E-06 |
| 5 | 1.9728436E-04 | -1.7101941E-05 | -4.6469995E-05 | 2.5490684E-06 | 6.7338484E-06 | -2.2622734E-07 | -5.8497409E-07 |
| 6 | -2.7912005E-04 | 2.2227864E-05 | 8.1774253E-05 | -4.6826616E-06 | -1.4764579E-05 | 5.5108847E-07 | 1.5986055E-06 |
| 8 | -3.2600895E-04 | 4.0804468E-05 | 4.7841442E-05 | -3.11668E-06 | -4.0587999E-06 | 1.3337393E-07 | 1.9937761E-07 |
| 9 | 1.6797502E-05 | 7.7381992E-07 | -2.5271349E-06 | -2.7750586E-08 | 1.857947E-07 | 6.0379179E-10 | -7.7489449E-09 |
| 13 | 1.7544247E-04 | 4.46053E-05 | -2.3740648E-05 | -7.1646069E-06 | 1.0699784E-06 | 6.9377667E-07 | 1.066366E-07 |
| 14 | -2.6282041E-04 | -9.8887466E-05 | 8.7523463E-05 | 1.5627706E-05 | -1.5729532E-05 | -1.5065929E-06 | 1.6167794E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.4024776E-10 | -3.9468466E-10 | -1.4005931E-12 | 4.5926449E-12 |
| 4 | -3.4310051E-08 | 2.6629668E-08 | 6.8763458E-10 | -1.8639125E-10 |
| 5 | 1.0989547E-08 | 2.7934098E-08 | -2.2480211E-10 | -5.636484E-10 |
| 6 | -3.4053141E-08 | -9.5057196E-08 | 8.6106468E-10 | 2.3854158E-09 |
| 8 | -3.039191E-09 | -5.2700662E-09 | 2.8980186E-11 | 5.8018397E-11 |
| 9 | -6.5203569E-12 | 1.7326258E-10 | 1.1887919E-14 | -1.6178088E-12 |
| 13 | -3.7160142E-08 | -1.4793756E-08 | 8.4584137E-10 | 5.0633695E-10 |
| 14 | 8.0863348E-08 | -8.9153167E-08 | -1.8504422E-09 | 2.0498111E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
