# Zoom lens, 7 elements, 4.75 mm, f/2.89

- lens: US7593166B2/example-i-lens-table-6
- source: US7593166B2
- example: Example I lens table 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.89
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 mm at f/2.89, with a half field
of 38.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1914 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5253 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.00603 | 1.7575 | air | asphere |
| 3 | 9.84465 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 19.18101 | 13.4181 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.2057 | 1.8 | 1.80359 / 40.8 | element 3, asphere |
| 7 | 28.2518 | 0.4 | 1.66052 / 31.9 | element 4 |
| 8 | 3.50466 | 0.4769 | air |  |
| 9 | 17.16501 | 1.5 | 1.487 / 70.4 | element 5 |
| 10 | -4.6713 | 0.4 | 1.89013 / 18.8 | element 6 |
| 11 | -7.01361 | 2.7689 | air |  |
| 12 | 15.49506 | 1.52 | 1.74993 / 45.4 | element 7, asphere |
| 13 | -178.29 | 4.7985 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.898403 | air | to the image |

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
| f | focal length |  | 4.7499 | mm | 0.019 | printed | lens table of Example I lens table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.89847 | mm | 0.006 | printed | lens table of Example I lens table 6 in text.md |
| ih | image height of the chief ray, magnitude | 38.1914 deg | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
