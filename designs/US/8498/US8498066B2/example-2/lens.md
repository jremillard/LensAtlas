# Projection zoom lens, 9 elements, 16 to 25.62 mm, f/2.55 to 3.24

- lens: US8498066B2/example-2
- source: US8498066B2
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16 to 25.62
- f_number: 2.55 to 3.24
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Hon Hai from the patent "Projection lens system with long back focal
length". It has 9 elements with 2 aspheric surfaces. The focal length is 16 to 25.62 mm at f/2.55 to
3.24. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 16 | 2.55 | not given | 19.86 | 22.74 |
| 2 | 25.62 | 3.24 | not given | 2.8 | 31.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.28 | 5.13 | 1.487 / 70.44 |  |
| 2 | 496.35 | 0.1 | air |  |
| 3 | 47.84 | 3.4 | 1.729 / 54.66 |  |
| 4 | 18.22 | 6.26 | air |  |
| 5 | 201.36 | 1.4 | 1.74 / 52.676 |  |
| 6 | 21.14 | 10.62 | air |  |
| 7 | 28.59 | 3.09 | 1.85 / 23.785 |  |
| 8 | 40.98 | d8 | air |  |
| 9 | 35.99 | 3.67 | 1.496 / 81.57 |  |
| 10 | -259.59 | 0.1 | air |  |
| 11 | 18.56 | 5.5 | 1.67 / 51.7585 |  |
| 12 | -536.96 | 0.3 | air |  |
| 13 | 365.99 | 4.8 | 1.728 / 28.32 |  |
| 14 | 28.1 | 1.39 | air |  |
| 15 | infinity | 2.57 | air | stop |
| 16 | -21.93 | 1.4 | 1.728 / 28.32 |  |
| 17 | 41.8 | 0.26 | air |  |
| 18 | 24.14 | 4.06 | 1.69036 / 52.86 | asphere |
| 19 | -20.313 | d19 | air | asphere |
| 20 | infinity | 1.05 | 1.511 / 60.40 | plane plate |
| 21 | infinity | 1.11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 1.874858 | -5.87979E-05 | 9.991033E-07 | -7.624939E-09 | 3.003012E-10 |
| 19 | -0.69899 | 3.56641E-05 | 1.114679E-06 | -1.627E-08 | 4.699E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.16 | printed | Table 4 |
| f_2 | focal length | position 2 | 25.62 | mm | 0.256 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop, number 50 in the patent, is surface 15 here; the surfaces after it are numbered one
  higher than in the patent.
- The last distance of the telephoto position is not printed. It follows from the printed total
  lengths and the change of space 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
