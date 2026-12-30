# Wide-angle projection lens, 14 mm, f/1.8

- lens: US8373935B2/embodiment-11
- source: US8373935B2
- example: Embodiment 11 (Tables 21 and 22), in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 1.8
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed projection lens by Young Optics. It throws the picture of a small display, which stands
behind the prism, onto a screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 9.818 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.8 | 1.367 | 1.49 / 70.41 | element 1 |
| 2 | 13 | 3.89 | air |  |
| 3 | 572.276 | 2.398 | 1.53 / 56.04 | element 2, asphere |
| 4 | 121.3 | 4.496 | air | asphere |
| 5 | -15.928 | 1.256 | 1.85 / 23.78 | element 3 |
| 6 | 38.644 | 7.353 | 1.80 / 42.37 | element 4 |
| 7 | -20.083 | 0.417 | air |  |
| 8 | 30.553 | 4.703 | 1.85 / 23.78 | element 5 |
| 9 | -101.977 | 19.636 | air |  |
| 10 | -13.649 | 1 | 1.73 / 28.53 | element 6 |
| 11 | 22.208 | 5.965 | 1.50 / 81.61 | element 7 |
| 12 | -17.675 | 0.12 | air |  |
| 13 | 43.34 | 6.409 | 1.70 / 55.41 | element 8 |
| 14 | -23.322 | 0.12 | air |  |
| 15 | 79.417 | 2.58 | 1.59 / 61.15 | element 9, asphere |
| 16 | -125.385 | 3 | air | asphere |
| 17 | infinity | 18.55 | 1.65 / 33.85 | prism of the projector |
| 18 | infinity | 1.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.578E-04 | -6.662E-07 | 3.857E-09 | -1.825E-11 | -2.758E-14 |
| 4 | 0 | 1.454E-04 | -7.621E-07 | 5.634E-09 | -5.493E-11 | 9.224E-14 |
| 15 | 0 | -3.324E-05 | -3.115E-08 | -7.503E-10 | 2.115E-12 | 0 |
| 16 | 0 | -7.597E-06 | 1.071E-08 | -8.268E-10 | 3.083E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.23 | printed | lens table of the text behind Table 22 |
| bf | paraxial image distance from the last surface |  | 1.9 | mm | 0.74 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The focal length of the table is 13.82 mm, the patent prints 14 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
