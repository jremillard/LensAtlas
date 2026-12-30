# Wide-angle projection lens, 13.76 mm, f/1.5

- lens: US8373935B2/embodiment-8
- source: US8373935B2
- example: Embodiment 8 (Tables 15 and 16), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.76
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
- Stop: 6.525 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.4 | 2 | 1.49 / 57.44 | element 1, asphere |
| 2 | 12.9 | 6.1 | air | asphere |
| 3 | 515 | 1.23 | 1.49 / 70.24 | element 2 |
| 4 | 20 | 6.65 | air |  |
| 5 | 20.09 | 6.25 | 1.83 / 37.16 | element 3 |
| 6 | -401.25 | 13.05 | air |  |
| 7 | -12 | 2.28 | 1.73 / 28.46 | element 4 |
| 8 | 21.63 | 6.82 | 1.62 / 63.33 | element 5 |
| 9 | -22.2 | 0.1 | air |  |
| 10 | 47.24 | 5.33 | 1.74 / 49.34 | element 6 |
| 11 | -53.17 | 0.1 | air |  |
| 12 | 26.95 | 7.33 | 1.5 / 81.61 | element 7 |
| 13 | -50.01 | 3.96 | air |  |
| 14 | 150.86 | 2.2 | 1.53 / 56.04 | element 8, asphere |
| 15 | 301.8 | 2.5 | air | asphere |
| 16 | infinity | 14 | 1.52 / 64.17 | prism of the projector |
| 17 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.56E-05 | -8.22E-07 | 3.88E-09 | -6.66E-12 | -1.88E-14 | 6.96E-17 |
| 2 | 0 | 7.35E-05 | -7.6E-07 | -3.84E-09 | 7.28E-11 | -4.69E-13 | 6.85E-16 |
| 14 | 0 | -7.27E-06 | -5.9E-07 | 2.02E-09 | -3.1E-12 | 0 | 0 |
| 15 | 0 | 6.39E-05 | -6.46E-07 | 2.19E-09 | -5.32E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.76 | mm | 0.14 | printed | lens table of the text behind Table 16 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.86 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The focal length of the table is 13.87 mm, the patent prints 13.76 mm: the indices are printed
  with two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
