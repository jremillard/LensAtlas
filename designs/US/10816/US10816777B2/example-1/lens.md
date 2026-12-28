# Wide-angle lens, 20 elements, -1 mm, f/1.91

- lens: US10816777B2/example-1
- source: US10816777B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 20
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -1
- f_number: 1.91
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging optical system, projection-type
display apparatus, and imaging apparatus". It has 20 elements and 4 aspheric surfaces. The focal
length is -1 mm at f/1.91, with a half field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 193.406 from surface 1.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.0 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.2258 | 0.736 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -14.483 | 1.6688 | air | asphere |
| 3 | 10.9737 | 0.3937 | 1.83481 / 42.72 | element 2 |
| 4 | 5.6865 | 1.4329 | air |  |
| 5 | 10.0545 | 0.2995 | 1.91082 / 35.25 | element 3 |
| 6 | 4.2275 | 2.5121 | air |  |
| 7 | -15.2778 | 0.2311 | 1.72916 / 54.68 | element 4 |
| 8 | 7.6744 | 5.2322 | air |  |
| 9 | 28.2991 | 1.2357 | 1.8061 / 33.27 | element 5 |
| 10 | -13.1238 | 0.6421 | air |  |
| 11 | 12.6584 | 0.4655 | 1.84666 / 23.78 | element 6 |
| 12 | 19.8736 | 9.218 | air |  |
| 13 | 12.0143 | 1.7218 | 1.497 / 81.61 | element 7 |
| 14 | -12.0143 | 0.2516 | air |  |
| 15 | 24.8613 | 2.3517 | 1.6779 / 55.34 | element 8 |
| 16 | -4.8915 | 0.2311 | 1.80518 / 25.46 | element 9 |
| 17 | 4.8915 | 2.4852 | 1.497 / 81.61 | element 10 |
| 18 | -12.0513 | 0.7514 | air |  |
| 19 | -7.151 | 0.9414 | 1.51007 / 56.24 | element 11, asphere |
| 20 | -5.3495 | 4.4056 | air | asphere |
| 21 | 22.9057 | 1.3282 | 1.84666 / 23.78 | element 12 |
| 22 | -34.7748 | 17.5452 | air |  |
| 23 | -64.7115 | 0.3252 | 1.8061 / 33.27 | element 13 |
| 24 | 9.2416 | 3.0414 | 1.63854 / 55.38 | element 14 |
| 25 | -12.6122 | 0.1712 | air |  |
| 26 | 8.7758 | 2.0539 | 1.6968 / 55.53 | element 15 |
| 27 | infinity | 4.7924 | air |  |
| 28 | 4.6731 | 0.1729 | 1.5927 / 35.31 | element 16 |
| 29 | 3.4032 | 1.9837 | air |  |
| 30 | infinity | 1.8913 | air | stop |
| 31 | -3.0344 | 0.1712 | 1.80518 / 25.46 | element 17 |
| 32 | 12.6113 | 1.1057 | 1.59282 / 68.62 | element 18 |
| 33 | -4.8375 | 0.0342 | air |  |
| 34 | -57.4762 | 2.2421 | 1.497 / 81.61 | element 19 |
| 35 | -4.7173 | 1.1502 | air |  |
| 36 | 13.8428 | 0.9568 | 1.92286 / 20.88 | element 20 |
| 37 | -27.2944 | 3.2889 | air |  |
| 38 | infinity | 6.7786 | 1.51633 / 64.14 |  |
| 39 | infinity | -0.000034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.54637830012 | 2.01886338917E-02 | 3.04781068356E-03 | -1.66980753548E-03 | 1.15429417184E-04 | 3.24922290688E-05 | -4.25310253922E-06 | -4.424038232E-07 |
| 2 | -70.3824677874 | 3.13586941536E-02 | -2.98964689719E-02 | 3.67720780583E-02 | -2.9908895764E-02 | 1.66698313622E-02 | -6.62751604291E-03 | 1.91468292851E-03 |
| 19 | -1.42607563899 | -5.09454517723E-03 | 1.31185597933E-02 | -5.61121731094E-03 | -1.63307542613E-03 | 2.43422641087E-03 | -3.4232295585E-04 | -4.52726719874E-04 |
| 20 | -0.407619701991 | -4.04953537606E-03 | 1.20598329724E-02 | -3.71023799538E-03 | -6.44658780079E-04 | 9.70585787563E-04 | -1.03674076851E-04 | -1.48103552761E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.24583214387E-08 | 4.28803815269E-09 | -1.00951714372E-09 | -3.92891001705E-11 | 9.18889234484E-12 | 2.85470712655E-13 | -6.07388735649E-14 |
| 2 | -4.0534017337E-04 | 6.28886770522E-05 | -7.07780560036E-06 | 5.62994464884E-07 | -2.99761923432E-08 | 9.48943639169E-10 | -1.2862397845E-11 |
| 19 | 1.54491862137E-04 | 3.70745455467E-05 | -2.33782347104E-05 | -2.02992210875E-07 | 1.72813768377E-06 | -1.75640809421E-07 | -5.97006266474E-08 |
| 20 | 3.79648774752E-05 | 1.13986447043E-05 | -5.11412323134E-06 | -1.53382005768E-07 | 3.27469250153E-07 | -3.32900553893E-08 | -8.90498788924E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -1.05868706563E-15 | 2.35744373296E-16 | 1.11611978262E-18 | -3.65821533272E-19 |
| 2 | 1.5165432843E-14 | -4.67027637181E-15 | -3.19013020747E-17 | 1.04236400636E-17 |
| 19 | 1.11319409883E-08 | 5.44742670244E-10 | -2.18070378051E-10 | 1.04246702834E-11 |
| 20 | 1.98801449334E-09 | 1.70675017265E-11 | -3.43377894734E-11 | 2.36140554713E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
