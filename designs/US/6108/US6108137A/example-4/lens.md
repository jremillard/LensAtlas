# Zoom lens for a compact camera, 7 elements, 28.84 to 54.5 mm, f/3.6 to 3.8

- lens: US6108137A/example-4
- source: US6108137A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.84 to 54.5
- f_number: 3.6 to 3.8
- half_field_deg: 37.795 to 21.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera, with three groups (positive, positive, negative) that all
move. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.6 | 37.795 | 1.4982 | 9.4277 | 7.8654 |
| 2 | 34.96 | 3.6 | 31.655 | 3.697 | 6.9076 | 12.9336 |
| 3 | 43.7 | 3.6 | 25.94 | 5.4706 | 4.3696 | 20.381 |
| 4 | 54.5 | 3.8 | 21.27 | 6.9324 | 2.2473 | 29.5356 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.9551 | 1.124 | 1.80610 / 33.27 | element 1 |
| 2 | -55.8857 | 0.125 | air |  |
| 3 | 29.2848 | 2.996 | 1.65160 / 58.44 | element 2 |
| 4 | -34.8723 | d4 | air |  |
| 5 | infinity | 2.497 | air | stop |
| 6 | -12.3396 | 3.746 | 1.62041 / 60.35 | element 3 |
| 7 | -25.6332 | 0.125 | air |  |
| 8 | 35.2613 | 1.873 | 1.80610 / 33.27 | element 4 |
| 9 | 14.021 | 4.994 | 1.66547 / 55.18 | element 5 |
| 10 | -16.2504 | d10 | air | asphere |
| 11 | -35.3452 | 2.497 | 1.68893 / 31.16 | element 6, asphere |
| 12 | -28.0856 | 2.747 | air |  |
| 13 | -13.6763 | 1.124 | 1.69350 / 53.31 | element 7 |
| 14 | 311.8111 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1.4876 | 9.94177E-05 | 4.55246E-07 | -3.21845E-09 | 5.95439E-11 |
| 11 | -3.5856 | 4.19305E-05 | 1.0118E-08 | 3.50672E-10 | 6.34925E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.1154 | printed | Tables 4a to 4c in text.md |
| f_2 | focal length | position 2 | 34.96 | mm | 0.1398 | printed | Tables 4a to 4c in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.1748 | printed | Tables 4a to 4c in text.md |
| f_4 | focal length | position 4 | 54.5 | mm | 0.218 | printed | Tables 4a to 4c in text.md |
| bf_1 | back focal distance | position 1 | 7.8654 | mm | 0.02 | printed | Tables 4a to 4c in text.md |
| bf_2 | back focal distance | position 2 | 12.9336 | mm | 0.02 | printed | Tables 4a to 4c in text.md |
| bf_3 | back focal distance | position 3 | 20.381 | mm | 0.02 | printed | Tables 4a to 4c in text.md |
| bf_4 | back focal distance | position 4 | 29.5356 | mm | 0.03 | printed | Tables 4a to 4c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.76935 for the index of element 8. It is 1.69350, the glass with its Abbe
  number: with it all printed focal lengths and image distances follow.
- The patent prints 5.95439E-13 for A10 of surface 10. It is 5.95439E-11: only then the lens is
  sharp to the edge of the aperture, and example 6 has a number of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
