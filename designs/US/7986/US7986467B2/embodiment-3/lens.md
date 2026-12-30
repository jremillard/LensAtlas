# Zoom lens, 6 elements, 4.11 to 11.72 mm, f/2.86 to 5.76

- lens: US7986467B2/embodiment-3
- source: US7986467B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 11.72
- f_number: 2.86 to 5.76
- half_field_deg: 30.1 to 10.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4.11 to 11.72 mm at f/2.86 to 5.76, with a half field
of 30.1 to 10.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 2.86 | 30.1 | 1.1 | 6.6 | 1.8 | 1.7 |
| 2 | 6.93 | 3.84 | 17.5 | 2.37 | 3.11 | 4.43 | 1.28 |
| 3 | 11.72 | 5.76 | 10.85 | 1.1 | 0.6 | 8.7 | 0.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.593 | 6.6 | 1.607 / 27 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 10.709 | 1.36 | 1.607 / 27 | element 2 |
| 4 | -20.138 | d4 | air | asphere |
| 5 | -8.544 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 6 | 12.851 | d6 | air |  |
| 7 | 2.942 | 1.4 | 1.583 / 59.5 | element 4, asphere |
| 8 | -5.284 | 0.4 | air | asphere |
| 9 | 8.138 | 1.32 | 1.821 / 24.1 | element 5 |
| 10 | 1.853 | d10 | air | asphere |
| 11 | -27.494 | 1.51 | 1.53 / 55.8 | element 6 |
| 12 | -3.489 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.363E-04 | 3.453E-07 | 7.367E-08 | 0 |
| 4 | 0 | 5.488E-04 | -3.692E-05 | 7.064E-06 | -3.573E-07 |
| 5 | 0 | 8.772E-04 | -5.95E-05 | 1.73E-05 | -1.696E-06 |
| 7 | 0 | -2.744E-03 | 3.004E-04 | -6.634E-05 | 6.312E-05 |
| 8 | 0 | 1.534E-02 | -2.012E-03 | 6.211E-04 | 0 |
| 10 | 0 | -1.993E-02 | 2.943E-03 | -1.475E-03 | 4.886E-05 |
| 12 | 0 | 6.813E-03 | 7.423E-05 | -5.449E-05 | 5.454E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 6.93 | mm | 0.0277 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11.72 | mm | 0.0469 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
