# Wide-angle projection lens, 14.02 mm, f/1.5

- lens: US8373935B2/embodiment-7
- source: US8373935B2
- example: Embodiment 7 (Tables 13 and 14), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.02
- f_number: 1.5
- half_field_deg: 30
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
- Stop: 7.93 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.5 | 1.87 | 1.49 / 57.44 | element 1, asphere |
| 2 | 12.75 | 10.01 | air | asphere |
| 3 | -18.6 | 1.51 | 1.7 / 30.13 | element 2 |
| 4 | 62.58 | 2.19 | air |  |
| 5 | -1256 | 5.67 | 1.79 / 44.2 | element 3 |
| 6 | -23.69 | 0.12 | air |  |
| 7 | 23 | 5.39 | 1.8 / 34.97 | element 4 |
| 8 | infinity | 15.86 | air |  |
| 9 | -15.08 | 2.15 | 1.76 / 23.38 | element 5 |
| 10 | 16.53 | 6.97 | 1.62 / 58.17 | element 6 |
| 11 | -21.34 | 0.12 | air |  |
| 12 | 28.35 | 6.44 | 1.7 / 55.53 | element 7 |
| 13 | -32.78 | 1.58 | air |  |
| 14 | 30.52 | 2.71 | 1.53 / 56.04 | element 8, asphere |
| 15 | 44.51 | 2.5 | air | asphere |
| 16 | infinity | 14 | 1.61 / 58.63 | prism of the projector |
| 17 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.51E-05 | -2.51E-07 | 1.5E-09 | -4.58E-12 | 9.08E-15 |
| 2 | 0 | 7.72E-06 | -3.17E-07 | -3.83E-10 | 5.1E-12 | -3.03E-14 |
| 14 | 0 | -2.91E-05 | -4.9E-07 | -1.22E-09 | 1.17E-11 | 0 |
| 15 | 0 | 1.65E-05 | -6.72E-07 | 2E-10 | 1.04E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.02 | mm | 0.0561 | printed | lens table of the text behind Table 14 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.88 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
