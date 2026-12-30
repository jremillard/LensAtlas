# Zoom lens, 11 elements, 1 to 7.6 mm, f/2.05 to 2.88

- lens: US5299064A/example-4
- source: US5299064A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 2.05 to 2.88
- half_field_deg: 27.05 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.6 mm at f/2.05 to 2.88, with a half
field of 27.05 to 3.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 27.05 | 0.21 | 2.15 | 0.58 | 0.41 | 0.1135698 |
| 2 | 2.9 | not given | not given | 1.39 | 0.96 | 0.28 | 0.72 | 0.09871332 |
| 3 | 7.6 | 2.88 | 3.85 | 2.09 | 0.27 | 0.6 | 0.4 | 0.09850977 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.6969 | 0.1458 | 1.80518 / 25.4 | element 1 |
| 2 | 3.1061 | 0.75 | 1.51633 / 64.2 | element 2 |
| 3 | -7.316 | 0.0417 | air |  |
| 4 | 2.5628 | 0.4792 | 1.804 / 46.6 | element 3 |
| 5 | 8.76 | d5 | air |  |
| 6 | -11.4642 | 0.1042 | 1.883 / 40.8 | element 4 |
| 7 | 0.906 | 0.3063 | air |  |
| 8 | -1.4866 | 0.1042 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1562 | 0.375 | 1.84666 / 23.8 | element 6 |
| 10 | 8.9788 | d10 | air |  |
| 11 | infinity | 0.21 | air | stop |
| 12 | 1.2926 | 0.5833 | 1.58913 / 61.2 | element 7, asphere |
| 13 | 47.7583 | d13 | air |  |
| 14 | 1.6104 | 0.1042 | 1.84666 / 23.8 | element 8 |
| 15 | 0.8966 | 0.025 | air |  |
| 16 | 0.9568 | 0.75 | 1.58913 / 61.2 | element 9 |
| 17 | -2.5346 | d17 | air | asphere |
| 18 | -3.8473 | 0.1042 | 1.8061 / 33.3 | element 10 |
| 19 | 3.2822 | 0.4792 | air | asphere |
| 20 | infinity | 0.8333 | 1.51633 / 64.2 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.085416 | -6.33017E-02 | 1.31009E-03 | -1.1463E-02 | -4.31135E-03 |
| 17 | -0.179415 | 1.07052E-01 | -1.70166E-01 | 3.9095E-01 | -7.38947E-01 |
| 19 | -0.551414 | -6.39075E-02 | 7.2134E-01 | -7.826E-01 | -1.20795E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 2.9 | mm | 0.02 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.02 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
