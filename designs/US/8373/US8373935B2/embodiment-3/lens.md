# Wide-angle projection lens, 14.94 mm, f/2

- lens: US8373935B2/embodiment-3
- source: US8373935B2
- example: Embodiment 3 (Tables 5 and 6), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.94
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
- Stop: 4.77 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.66 | 2 | 1.49 / 57.44 | element 1, asphere |
| 2 | 9 | 6.76 | air | asphere |
| 3 | -13.87 | 4.4 | 1.66 / 50.88 | element 2 |
| 4 | -22.9 | 0.12 | air |  |
| 5 | 22.52 | 3.79 | 1.74 / 49.34 | element 3 |
| 6 | -31.18 | 9.54 | air |  |
| 7 | -10.82 | 1.79 | 1.53 / 56.04 | element 4, asphere |
| 8 | -14.75 | 1.61 | air | asphere |
| 9 | -12.75 | 1.2 | 1.78 / 25.68 | element 5 |
| 10 | 28.53 | 7.14 | 1.74 / 49.34 | element 6 |
| 11 | -14.34 | 0.1 | air |  |
| 12 | 31.02 | 5.75 | 1.62 / 63.33 | element 7 |
| 13 | -35.03 | 4.85 | air |  |
| 14 | infinity | 16 | 1.61 / 58.63 | prism of the projector |
| 15 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.41E-04 | -2.69E-06 | 2.75E-08 | -1.45E-10 | 1.86E-13 |
| 2 | 0 | 2.85E-04 | -1.73E-06 | -3.67E-09 | 7.61E-10 | -4.93E-12 |
| 7 | 0 | 8.81E-04 | -2.28E-07 | -2.19E-07 | 2.53E-09 | 0 |
| 8 | 0 | 8.56E-04 | 3.29E-06 | -2.11E-07 | 1.85E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.94 | mm | 0.0598 | printed | lens table of the text behind Table 6 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.66 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
