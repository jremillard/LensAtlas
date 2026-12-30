# Wide-angle projection lens, 14.79 mm, f/2

- lens: US8373935B2/embodiment-1
- source: US8373935B2
- example: Embodiment 1 (Tables 1 and 2), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.79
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
- Stop: 6.345 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.5 | 2 | 1.49 / 57.44 | element 1, asphere |
| 2 | 7.6 | 12.61 | air | asphere |
| 3 | 68.5 | 3.65 | 1.77 / 49.62 | element 2 |
| 4 | -18 | 12.69 | air |  |
| 5 | -19.6 | 1.2 | 1.85 / 23.78 | element 3 |
| 6 | 27.3 | 1.02 | air |  |
| 7 | 41 | 6.03 | 1.62 / 63.33 | element 4 |
| 8 | -15.5 | 0.15 | air |  |
| 9 | 32.36 | 6.14 | 1.53 / 55.95 | element 5, asphere |
| 10 | -30.4 | 5.24 | air | asphere |
| 11 | infinity | 16 | 1.59 / 61.27 | prism of the projector |
| 12 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.914E-04 | -1.115E-05 | 1.633E-07 | -1.441E-09 | 5.503E-12 |
| 2 | 0 | 4.65E-04 | -1.145E-05 | -6.585E-08 | 4.217E-09 | -7.134E-11 |
| 9 | 0 | -7.561E-06 | 3.08E-08 | -1.637E-09 | -2.809E-13 | 0 |
| 10 | 0 | 2.938E-05 | 4.399E-08 | -3.214E-09 | 8.504E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.79 | mm | 0.0592 | printed | lens table of the text behind Table 2 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.76 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
