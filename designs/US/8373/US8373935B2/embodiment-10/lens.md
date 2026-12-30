# Wide-angle projection lens, 13.69 mm, f/1.5

- lens: US8373935B2/embodiment-10
- source: US8373935B2
- example: Embodiment 10 (Tables 19 and 20), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.69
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
- Stop: 5.93 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.21 | 2 | 1.49 / 57.44 | element 1, asphere |
| 2 | 11.6 | 13.36 | air | asphere |
| 3 | -18.67 | 2 | 1.58 / 40.25 | element 2 |
| 4 | 61.73 | 1.52 | air |  |
| 5 | 60.4 | 5.55 | 1.77 / 49.6 | element 3 |
| 6 | -26.29 | 0.1 | air |  |
| 7 | 26.69 | 4.24 | 1.77 / 49.6 | element 4 |
| 8 | -196.54 | 11.86 | air |  |
| 9 | -23.14 | 2 | 1.53 / 55.95 | element 5, asphere |
| 10 | -35.62 | 1.67 | air | asphere |
| 11 | -19.93 | 1.2 | 1.80 / 25.43 | element 6 |
| 12 | 15.68 | 8.39 | 1.63 / 59.14 | element 7 |
| 13 | -18.61 | 0.1 | air |  |
| 14 | 34.57 | 6.56 | 1.77 / 49.6 | element 8 |
| 15 | -35.27 | 2.5 | air |  |
| 16 | infinity | 16 | 1.61 / 58.63 | prism of the projector |
| 17 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.47E-04 | -1.57E-06 | 1.04E-08 | -3.89E-11 | 6.012E-14 |
| 2 | 0 | 1.53E-04 | -9.85E-07 | -9.54E-09 | 1.95E-10 | -1.08E-12 |
| 9 | 0 | 3.41E-04 | -2.09E-06 | -1.34E-08 | 1.22E-10 | 0 |
| 10 | 0 | 4.15E-04 | -1.2E-06 | -2.31E-08 | 1.2E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.69 | mm | 0.0548 | printed | lens table of the text behind Table 20 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.86 | printed | Table 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
