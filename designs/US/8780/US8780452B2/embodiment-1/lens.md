# Zoom lens, 9 elements, 4.9 to 41.67 mm, f/3.34 to 6.09

- lens: US8780452B2/embodiment-1
- source: US8780452B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 41.67
- f_number: 3.34 to 6.09
- half_field_deg: 39.9 to 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 9 elements
and 6 aspheric surfaces. The focal length is 4.9 to 41.67 mm at f/3.34 to 6.09. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.9 | 3.34 | 39.9 | 0.35 | 8.996 | 5.434 | 3.994 |
| 2 | 14.31 | 5.06 | 14.6 | 7.658 | 4.338 | 14.301 | 2.55 |
| 3 | 41.67 | 6.09 | 5.1 | 15.446 | 0.759 | 18.89 | 2.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.406 | 0.6 | 1.8467 / 23.7 | element 1 |
| 2 | 14.066 | 2.91 | 1.6188 / 63.8 | element 2 |
| 3 | -89.35 | d3 | air | asphere |
| 4 | 95 | 0.3 | 1.8014 / 45.4 | element 3, asphere |
| 5 | 4.59 | 2.27 | air | asphere |
| 6 | -9.11 | 0.4 | 1.6968 / 55.4 | element 4 |
| 7 | 41.3 | 0.23 | air |  |
| 8 | 13.01 | 0.99 | 1.9459 / 17.9 | element 5 |
| 9 | 211.5 | d9 | air |  |
| 10 | infinity | -0.35 | air | stop |
| 11 | 4.869 | 2.6 | 1.8344 / 37.2 | element 6, asphere |
| 12 | 18.15 | 0.6 | 1.9229 / 20.8 | element 7 |
| 13 | 4.314 | 0.22 | air |  |
| 14 | 7.77 | 1.4 | 1.5831 / 59.4 | element 8 |
| 15 | -9.79 | d15 | air |  |
| 16 | 14.884 | 1.46 | 1.5247 / 56.4 | element 9, asphere |
| 17 | -58.972 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.4355E-05 | 9.6092E-10 | -2.9194E-10 | 0 |
| 4 | 0 | -2.3596E-05 | 3.8225E-06 | -2.3109E-07 | 0 |
| 5 | 0 | -2.1372E-04 | 7.1355E-08 | 2.3251E-06 | -1.4992E-07 |
| 11 | 0 | -6.393E-04 | -1.6474E-05 | 4.3378E-06 | -6.9696E-07 |
| 16 | 0 | 9.1687E-05 | -1.7831E-05 | -6.0418E-07 | 0 |
| 17 | 0 | 3.1208E-04 | -4.1992E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.31 | mm | 0.0572 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 41.67 | mm | 0.167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
