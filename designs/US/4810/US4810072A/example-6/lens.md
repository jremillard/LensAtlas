# Zoom lens, 10 elements, 29 to 67.8 mm, f/3.6 to 4.6

- lens: US4810072A/example-6
- source: US4810072A
- example: Numerical Example 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 30.741 | 0.088 | 2.169 | 36.324 |
| 2 | 48.4 | not given | not given | 9.732 | 6.085 | 11.173 | 36.32467 |
| 3 | 67.8 | 4.6 | 17.7 | 0.745 | 12.083 | 20.177 | 36.32599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.76 | 1.85 | 1.834 / 37.2 | element 1, asphere |
| 2 | 19.66 | 7 | air |  |
| 3 | -204.6 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 59.51 | 2.1 | air |  |
| 5 | 35.58 | 3.7 | 1.80518 / 25.4 | element 3 |
| 6 | 233.31 | d6 | air |  |
| 7 | 39.72 | 3.2 | 1.6516 / 58.6 | element 4 |
| 8 | 948.73 | 1.8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 26.44 | 4 | 1.60311 / 60.7 | element 5 |
| 11 | 75.94 | 0.28 | air |  |
| 12 | 21.6 | 4.6 | 1.60729 / 59.4 | element 6 |
| 13 | 54.69 | 1 | air |  |
| 14 | -838.54 | 3.2 | 1.84666 / 23.9 | element 7 |
| 15 | 16.16 | 2.1 | air |  |
| 16 | 100.37 | 2.6 | 1.69895 / 30.1 | element 8 |
| 17 | -37.77 | d17 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -60.59 | 1.3 | 1.7859 / 44.2 | element 9 |
| 20 | 666.96 | 3.5 | 1.53172 / 48.9 | element 10 |
| 21 | -40.66 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.8E-07 | 1.14E-09 | 1.51E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | Numerical Example 6 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 18 is an opening that cuts off stray light (flare cut); it moves on its own.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
