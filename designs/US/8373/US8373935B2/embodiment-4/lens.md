# Wide-angle projection lens, 14.74 mm, f/2

- lens: US8373935B2/embodiment-4
- source: US8373935B2
- example: Embodiment 4 (Tables 7 and 8), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.74
- f_number: 2
- half_field_deg: 27.8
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
- Stop: 6.33 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.2 | 1.86 | 1.49 / 57.44 | element 1, asphere |
| 2 | 10 | 7.43 | air | asphere |
| 3 | -18 | 2.62 | 1.49 / 70.24 | element 2 |
| 4 | -23.52 | 0.1 | air |  |
| 5 | 15.74 | 4.21 | 1.79 / 44.2 | element 3 |
| 6 | -1296.7 | 12.66 | air |  |
| 7 | -9.07 | 1.19 | 1.76 / 26.52 | element 4 |
| 8 | 25.74 | 7.13 | 1.62 / 63.33 | element 5 |
| 9 | -13.12 | 0.1 | air |  |
| 10 | 25.26 | 7.23 | 1.74 / 49.34 | element 6 |
| 11 | -36.53 | 0.1 | air |  |
| 12 | 35 | 2.61 | 1.53 / 56.04 | element 7, asphere |
| 13 | 52.1 | 2 | air | asphere |
| 14 | infinity | 16 | 1.61 / 58.63 | prism of the projector |
| 15 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.87E-04 | -2.96E-06 | 2.93E-08 | -1.57E-10 | 3.43E-13 |
| 2 | 0 | 1.65E-04 | -2.79E-06 | -7.98E-09 | 5.03E-10 | -4.48E-12 |
| 12 | 0 | -6.23E-05 | -1E-06 | 9.89E-10 | 1.31E-11 | 0 |
| 13 | 0 | -1.97E-05 | -1.37E-06 | 5.62E-09 | -2.61E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.74 | mm | 0.16 | printed | lens table of the text behind Table 8 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.55 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The focal length of the table is 14.86 mm, the patent prints 14.74 mm: the indices are printed
  with two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
