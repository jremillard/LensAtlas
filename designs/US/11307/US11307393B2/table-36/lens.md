# Zoom lens, 17 elements, 15.5 to 43.7 mm, f/2.9

- lens: US11307393B2/table-36
- source: US11307393B2
- example: Table 36, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 43.7
- f_number: 2.9
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 17 elements and 5 aspheric surfaces. The focal length is 15.5 to 43.7 mm
at f/2.9, with a half field of 44.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 2.9 | 44.3 | 1.27 | 3.251 | 11.988 | 14.454 | 16.804 | 35.592979 |
| 2 | 26 | 2.9 | not given | 14.385 | 10.741 | 4.498 | 7.158 | 7.047 | 50.30802 |
| 3 | 43.7 | 2.9 | not given | 30.919 | 13.039 | 2.2 | 3 | 2.27 | 67.80715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.785 | 2.17 | 1.89286 / 20.36 | element 1 |
| 2 | 102 | 4.5 | 1.51742 / 52.43 | element 2 |
| 3 | 252.412 | 0.15 | air |  |
| 4 | 73.641 | 5.4 | 1.6968 / 55.53 | element 3 |
| 5 | 462.457 | d5 | air |  |
| 6 | 81.668 | 1.6 | 1.9515 / 29.83 | element 4, asphere |
| 7 | 18.244 | 10.5 | air |  |
| 8 | -43 | 1.2 | 1.72916 / 54.09 | element 5 |
| 9 | 36.802 | 6.5 | 1.90366 / 31.31 | element 6 |
| 10 | -52.61 | d10 | air |  |
| 11 | -40 | 0.9 | 1.788 / 47.37 | element 7 |
| 12 | 36.096 | 4.02 | 1.85478 / 24.8 | element 8 |
| 13 | -110.287 | d13 | air |  |
| 14 | -172.999 | 1.3 | 1.80139 / 45.45 | element 9, asphere |
| 15 | 30 | 3.2 | 1.6727 / 32.1 | element 10 |
| 16 | 141.865 | d16 | air |  |
| 17 | infinity | 1.4 | air | stop |
| 18 | 45.066 | 5 | 1.88202 / 37.22 | element 11, asphere |
| 19 | -104.442 | 0.2 | air |  |
| 20 | 40.401 | 6.8 | 1.43875 / 94.94 | element 12 |
| 21 | -39.367 | 1.2 | 2.0509 / 26.94 | element 13 |
| 22 | 102.564 | d22 | air |  |
| 23 | 39.054 | 5 | 1.59201 / 67.02 | element 14, asphere |
| 24 | -142.331 | 6.804 | air |  |
| 25 | 57.37 | 4 | 1.90043 / 37.37 | element 15 |
| 26 | -169.112 | 0.2 | air |  |
| 27 | -721.402 | 1.1 | 1.883 / 40.8 | element 16 |
| 28 | 19.345 | 6.5 | 1.4971 / 81.56 | element 17 |
| 29 | -84.51 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.64346E-06 | -2.4787E-09 | -4.61506E-13 | -7.42412E-17 |
| 14 | 0 | 3.17941E-06 | 4.43317E-09 | 0 | 0 |
| 18 | 0 | -9.1832E-07 | 1.42386E-09 | 4.71883E-13 | 0 |
| 23 | 0 | -4.01194E-06 | -2.63557E-10 | 0 | 0 |
| 29 | 0 | 8.71569E-06 | 1.73183E-09 | 1.40611E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | lens table of Table 36 in text.md |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | lens table of Table 36 in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | lens table of Table 36 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
