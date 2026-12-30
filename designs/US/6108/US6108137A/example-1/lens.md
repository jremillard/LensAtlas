# Zoom lens for a compact camera, 5 elements, 30.9 to 82.38 mm, f/4 to 10.66

- lens: US6108137A/example-1
- source: US6108137A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 30.9 to 82.38
- f_number: 4 to 10.66
- half_field_deg: 28.035 to 11.766
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera, with two groups (positive, negative) that both move. 5
elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 30.9 | 4 | 28.035 | 10.88 | 8.2498 |
| 2 | 41.39 | 5.36 | 22.077 | 7.375 | 17.7549 |
| 3 | 50.65 | 6.56 | 18.522 | 5.4883 | 26.1413 |
| 4 | 59.16 | 7.66 | 16.086 | 4.2741 | 33.8556 |
| 5 | 67.92 | 8.79 | 14.144 | 3.3432 | 41.7865 |
| 6 | 82.38 | 10.66 | 11.766 | 2.2385 | 54.8918 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.3647 | 1 | 1.75520 / 27.53 | element 1 |
| 2 | -244.1037 | 0.8 | air |  |
| 3 | 24.0722 | 1.5 | 1.58518 / 30.24 | element 2, asphere |
| 4 | 20.0351 | 2.8 | air |  |
| 5 | 59.3499 | 5 | 1.48749 / 70.45 | element 3 |
| 6 | -9.8674 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -46.4513 | 3 | 1.58518 / 30.24 | element 4, asphere |
| 9 | -19.147 | 3.1 | air |  |
| 10 | -8.8305 | 1 | 1.78590 / 43.93 | element 5 |
| 11 | -47.9595 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.1773E-04 | -2.9651E-06 | -2.6778E-08 | 8.5397E-13 |
| 8 | 0 | 8.6247E-05 | 2.3347E-06 | -4.7199E-08 | 6.1192E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.1236 | printed | Tables 1a to 1c in text.md |
| f_2 | focal length | position 2 | 41.39 | mm | 0.1656 | printed | Tables 1a to 1c in text.md |
| f_3 | focal length | position 3 | 50.65 | mm | 0.2026 | printed | Tables 1a to 1c in text.md |
| f_4 | focal length | position 4 | 59.16 | mm | 0.2366 | printed | Tables 1a to 1c in text.md |
| f_5 | focal length | position 5 | 67.92 | mm | 0.2717 | printed | Tables 1a to 1c in text.md |
| f_6 | focal length | position 6 | 82.38 | mm | 0.3295 | printed | Tables 1a to 1c in text.md |
| bf_1 | back focal distance | position 1 | 8.2498 | mm | 0.02 | printed | Tables 1a to 1c in text.md |
| bf_2 | back focal distance | position 2 | 17.7549 | mm | 0.02 | printed | Tables 1a to 1c in text.md |
| bf_3 | back focal distance | position 3 | 26.1413 | mm | 0.026 | printed | Tables 1a to 1c in text.md |
| bf_4 | back focal distance | position 4 | 33.8556 | mm | 0.034 | printed | Tables 1a to 1c in text.md |
| bf_5 | back focal distance | position 5 | 41.7865 | mm | 0.042 | printed | Tables 1a to 1c in text.md |
| bf_6 | back focal distance | position 6 | 54.8918 | mm | 0.055 | printed | Tables 1a to 1c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.77520 for the index of element 1. It is 1.75520, the glass of its Abbe number
  27.53: with it all six printed focal lengths and image distances follow.
- The patent prints the eighth and tenth order terms in exchanged columns. They are sorted by their
  size.
- The patent prints 8.62470E-4 for the fourth order term of surface 8. It is 8.62470E-5: only then
  the lens is sharp over the aperture and the field at all six positions.
- The place of the stop is told in the text and drawing, not in the table: surface 7 stands for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
