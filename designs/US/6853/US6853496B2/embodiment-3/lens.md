# Zoom lens, 9 elements, 7.8 to 40.39 mm, f/2.8 to 4.6

- lens: US6853496B2/embodiment-3
- source: US6853496B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 7.8 to 40.39
- f_number: 2.8 to 4.6
- half_field_deg: 32.3 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 7.8 to 40.39 mm at f/2.8 to 4.6, with a half field of 32.3 to
6.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 2.8 | 32.3 | 0.73 | 21.96 | 20.99 | 8.51 | 2.34 | 0.800471 |
| 2 | 11.7 | 3.2 | 21.4 | 6.14 | 16.55 | 15.58 | 11.58 | 1.72 | 0.80296 |
| 3 | 18 | 3.6 | 14 | 11.25 | 11.44 | 10.47 | 14.81 | 1.5 | 0.798703 |
| 4 | 40.39 | 4.6 | 6.4 | 19.78 | 2.91 | 1.94 | 20.62 | 2.91 | 0.789022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.033 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.377 | 3 | 1.75500 / 52.3 | element 2 |
| 3 | 1255.273 | d3 | air |  |
| 4 | 28.83 | 0.8 | 1.88300 / 40.8 | element 3 |
| 5 | 8.179 | 3.1 | air |  |
| 6 | -24.064 | 0.8 | 1.77250 / 49.6 | element 4 |
| 7 | 24.387 | 0.4 | air |  |
| 8 | 13.009 | 2.3 | 1.84666 / 23.8 | element 5, asphere |
| 9 | 84.939 | d9 | air |  |
| 10 | 10.785 | 2.79 | 1.58913 / 61.2 | element 6, asphere |
| 11 | -28.209 | 0.1 | air | asphere |
| 12 | 5.621 | 2.4 | 1.49700 / 81.6 | element 7 |
| 13 | 9.05 | 0.8 | 1.84666 / 23.8 | element 8 |
| 14 | 4.504 | d14 | air |  |
| 15 | 14.262 | 2 | 1.69680 / 55.5 | element 9 |
| 16 | 51.252 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -6.6384E-05 | -6.6782E-07 | 1.4929E-09 |
| 10 | 0 | 7.3414E-06 | 2.8932E-06 | 2.692E-07 |
| 11 | 0 | 2.2084E-04 | 3.7592E-06 | 3.4787E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.0312 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11.7 | mm | 0.0468 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 40.39 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The radius of surface 11 is printed as 28.209, without the minus sign that all other examples
  have. Only with -28.209 the focal lengths and the image distance fit, at all four positions. The
  sign was put back.
- The patent says that the stop is 0.97 mm in front of surface 10. s9 is the space d9 less these
  0.97 mm.
