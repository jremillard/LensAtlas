# Projector zoom lens, 11 elements, 17 to 14.4 mm, f/2.36 to 2.15

- lens: US6545817B2/example-6
- source: US6545817B2
- example: Example 6
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17 to 14.4
- f_number: 2.36 to 2.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for a liquid crystal projector, by Minolta, with one aspheric surface and room for
a prism between lens and panel.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d14 | bf |
|---|---|---|---|---|---|---|
| 1 | 17 | 2.36 | 5.007 | 10.868 | 7.417 | 9.016505 |
| 2 | 15.8 | not given | 6.987 | 11.332 | 4.973 | 9.016583 |
| 3 | 14.4 | 2.15 | 10.68 | 10.864 | 1.748 | 9.01664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.432 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 26.599 | 3.918 | air |  |
| 3 | 26.88 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 17 | 12.385 | air | asphere |
| 5 | 62.713 | 2 | 1.5168 / 64.2 | element 3 |
| 6 | 23.365 | d6 | air |  |
| 7 | 30.942 | 6.727 | 1.7552 / 27.53 | element 4 |
| 8 | 2403.095 | 0.3 | air |  |
| 9 | 17.895 | 6.566 | 1.62041 / 60.34 | element 5 |
| 10 | 10.383 | d10 | air |  |
| 11 | infinity | 1.586 | air | stop |
| 12 | 46.264 | 3 | 1.7552 / 27.53 | element 6 |
| 13 | 22.335 | 8 | 1.5168 / 64.2 | element 7 |
| 14 | -16.372 | d14 | air |  |
| 15 | -23.15 | 2 | 1.7552 / 27.53 | element 8 |
| 16 | 59.938 | 2.252 | air |  |
| 17 | -89.916 | 4.479 | 1.62041 / 60.34 | element 9 |
| 18 | -28.43 | 0.3 | air |  |
| 19 | 119.51 | 5.945 | 1.62041 / 60.34 | element 10 |
| 20 | -54.023 | 0.3 | air |  |
| 21 | 52.896 | 7.932 | 1.717 / 47.98 | element 11 |
| 22 | -75.484 | 2 | air |  |
| 23 | infinity | 21 | 1.5168 / 64.2 | prism |
| 24 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.64645 | 5.2672E-06 | -1.7983E-08 | 5.9083E-11 | -8.358E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | heading of example 6 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | heading of example 6 |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | heading of example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Epsilon of the patent is 1 + K. The table above has K.
- The light runs from the screen to the panel in this table, against the direction in the projector.
  The text asks for a half field of 35 degrees or more at the wide end, without a number for this
  example.
- The table was read by an AI from the text of the patent and traced before it was taken.
