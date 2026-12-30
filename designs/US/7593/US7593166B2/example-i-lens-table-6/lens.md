# Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.94

- lens: US7593166B2/example-i-lens-table-6
- source: US7593166B2
- example: Example I-6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.623
- f_number: 2.89 to 5.94
- half_field_deg: 38.19 to 12.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.623 mm at f/2.89 to 5.94,
with a half field of 38.19 to 12.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7499 | 2.88633 | 38.1914 | 13.4181 | 2.7689 | 4.7985 | 0.898403 |
| 2 | 8.7825 | 3.8954 | 22.5844 | 5.5085 | 9.1885 | 4.1973 | 0.878779 |
| 3 | 16.6233 | 5.94295 | 12.0699 | 1.356 | 20.2741 | 2.4331 | 0.879066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5253 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.00603 | 1.7575 | air | asphere |
| 3 | 9.84465 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 19.18101 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.2057 | 1.8 | 1.80359 / 40.8 | element 3, asphere |
| 7 | 28.2518 | 0.4 | 1.66052 / 31.9 | element 4 |
| 8 | 3.50466 | 0.4769 | air |  |
| 9 | 17.16501 | 1.5 | 1.487 / 70.4 | element 5 |
| 10 | -4.6713 | 0.4 | 1.89013 / 18.8 | element 6 |
| 11 | -7.01361 | d11 | air |  |
| 12 | 15.49506 | 1.52 | 1.74993 / 45.4 | element 7, asphere |
| 13 | -178.29 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.832021 | 3.17792E-04 | -6.57172E-06 | 1.25895E-06 | -1.02019E-07 | 3.76513E-09 | -4.65581E-11 |
| 3 | 0 | 1.068E-04 | -2.12864E-06 | -3.64607E-08 | 4.8406E-09 | -1.01672E-10 | 3.27219E-12 |
| 6 | -0.209484 | -2.77235E-04 | -1.38421E-05 | 3.37592E-06 | -4.05131E-07 | 0 | 0 |
| 12 | 0 | 3.01495E-04 | -1.62661E-05 | 2.96182E-07 | 0 | 0 | 0 |
| 13 | 0 | 5.7428E-04 | -3.08583E-05 | 6.59337E-07 | -4.96844E-09 | 4.22418E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7499 | mm | 0.019 | printed | lens table of Example I-6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89847 | mm | 0.006 | printed | lens table of Example I-6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.1914 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-6 in text.md |
| f_2 | focal length | position 2 | 8.7825 | mm | 0.0351 | printed | lens table of Example I-6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8789 | mm | 0.006 | printed | lens table of Example I-6 in text.md |
| f_3 | focal length | position 3 | 16.6233 | mm | 0.0665 | printed | lens table of Example I-6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87936 | mm | 0.006 | printed | lens table of Example I-6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
