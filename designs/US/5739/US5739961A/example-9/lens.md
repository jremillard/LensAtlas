# Zoom lens, 11 elements, 1 to 14.86 mm, f/1.85 to 2.85

- lens: US5739961A/example-9
- source: US5739961A
- example: Example 9 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.86
- f_number: 1.85 to 2.85
- half_field_deg: 34.75 to 2.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 14.86 mm at f/1.85 to 2.85, with a half field of 34.75 to 2.67
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.75 | 0.17 | 5.56 | 1.88 | 0.9415592 |
| 2 | 6.2 | not given | not given | 3.74 | 0.86 | 1.12 | 2.815833 |
| 3 | 14.86 | 2.85 | 2.67 | 5.27 | 0.25 | 2.12 | 0.8893833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.441 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.435 | 0.39 | air |  |
| 3 | 10.648 | 0.87 | 1.6968 / 55.5 | element 2 |
| 4 | -108.963 | 0.04 | air |  |
| 5 | 5.386 | 1.08 | 1.6968 / 55.5 | element 3 |
| 6 | 152.69 | d6 | air |  |
| 7 | 8.129 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.737 | 0.75 | air |  |
| 9 | -3.124 | 0.15 | 1.6968 / 55.5 | element 5 |
| 10 | 1.98 | 0.2 | air |  |
| 11 | 2.42 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 10.697 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 4.989 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -3.222 | 0.05 | air |  |
| 16 | -2.779 | 0.22 | 1.60342 / 38 | element 8 |
| 17 | -5.58 | d17 | air |  |
| 18 | 3.673 | 0.17 | 1.84666 / 23.8 | element 9 |
| 19 | 1.91 | 0.74 | 1.51823 / 59 | element 10 |
| 20 | -6.098 | 0.22 | air |  |
| 21 | 26.442 | 0.41 | 1.51823 / 59 | element 11 |
| 22 | -10.127 | 1.08 | air |  |
| 23 | infinity | 1.08 | 1.51633 / 64.2 | filter or cover plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 8.6e-09 | -2.68595E-03 | -2.70202E-04 | -5.30276E-05 | 4.3316E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 6.2 | mm | 0.0248 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- The aspheric terms are taken from the twin patent US5754346A: -2.70202E-4 and -5.30276E-5 for A6
  and A8. This text has the two exponents the other way round.
- The table was read by an AI from the text of the patent and traced before it was taken.
