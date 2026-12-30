# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6072637A/embodiment-6-lens-table-9
- source: US6072637A
- example: Embodiment 6 lens table 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | not given | 2.742 | 19.6 | 22.237 | 8.685824 |
| 2 | 87.3 | 7 | not given | 18.742 | 16.546 | 10.475 | 38.503663 |
| 3 | 178 | 9.5 | not given | 37.742 | 12.185 | 2.5 | 72.835845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.928 | 1.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.683 | 0.5 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 356.491 | d4 | air |  |
| 5 | -55.734 | 1.4 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.6 | 1.78472 / 25.75 | element 4 |
| 8 | 109.536 | d8 | air | asphere |
| 9 | infinity | 0.5 | air | stop |
| 10 | 23.049 | 1.735 | 1.84666 / 23.82 | element 5 |
| 11 | 14.235 | 0.3 | air |  |
| 12 | 14.42 | 4.7 | 1.51728 / 69.43 | element 6 |
| 13 | -21.587 | 0.2 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | -56.164 | 4.3 | 1.84666 / 23.82 | element 7, asphere |
| 16 | -24.443 | 3.3 | air | asphere |
| 17 | -14.078 | 1.302 | 1.744 / 44.93 | element 8 |
| 18 | 227.83 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.0387E-06 | 1.4003E-08 | -1.9371E-10 | 1.0911E-12 | -2.2935E-15 |
| 5 | 0 | 2.2111E-05 | 7.1361E-08 | -1.9282E-10 | 1.2651E-13 | -2.7882E-15 |
| 8 | 0 | 3.4892E-05 | 9.0608E-08 | 2.1963E-09 | -1.1066E-11 | 2.8057E-15 |
| 13 | 0 | 1.1678E-05 | 4.7826E-07 | -1.6743E-08 | 2.3096E-10 | -2.5236E-14 |
| 15 | 0 | 1.5706E-06 | -8.7296E-08 | 4.5867E-09 | -2.5741E-11 | -8.1964E-16 |
| 16 | 0 | -1.9052E-05 | -1.4488E-07 | 2.4153E-09 | 7.56E-12 | -1.2536E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 6 lens table 9 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 6 lens table 9 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | lens table of Embodiment 6 lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 55.734 and taken as -55.734. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
