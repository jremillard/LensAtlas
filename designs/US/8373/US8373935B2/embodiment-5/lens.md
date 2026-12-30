# Wide-angle projection lens, 14.69 mm, f/2

- lens: US8373935B2/embodiment-5
- source: US8373935B2
- example: Embodiment 5 (Tables 9 and 10), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.69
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
- Stop: 5.571 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34 | 2.5 | 1.49 / 57.44 | element 1, asphere |
| 2 | 10.65 | 6.385 | air | asphere |
| 3 | -13.95 | 1 | 1.73 / 28.53 | element 2 |
| 4 | -139.5 | 0.739 | air |  |
| 5 | -40.1 | 3.39 | 1.83 / 37.3 | element 3 |
| 6 | -16.201 | 0.12 | air |  |
| 7 | 15.465 | 3.805 | 1.83 / 37.3 | element 4 |
| 8 | 154.696 | 11.142 | air |  |
| 9 | -10.688 | 1 | 1.76 / 23.38 | element 5 |
| 10 | 13.516 | 5.917 | 1.60 / 61.27 | element 6 |
| 11 | -19.8 | 0.12 | air |  |
| 12 | 32.5 | 6.798 | 1.77 / 49.62 | element 7 |
| 13 | -22.58 | 0.12 | air |  |
| 14 | 133.359 | 2.591 | 1.53 / 56.04 | element 8, asphere |
| 15 | -66.584 | 2 | air | asphere |
| 16 | infinity | 16 | 1.61 / 58.63 | prism of the projector |
| 17 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.26E-04 | -1.195E-06 | 6.7E-09 | -1.25E-11 |
| 2 | 0 | 1.22E-04 | -1.25E-06 | -4.5E-09 | 8.318E-11 |
| 14 | 0 | -3.775E-05 | -1.647E-07 | -5.75E-09 | 3.073E-11 |
| 15 | 0 | 3.59E-05 | -2.811E-07 | -4.788E-09 | 2.916E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.69 | mm | 0.086 | printed | lens table of the text behind Table 10 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.74 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The focal length of the table is 14.62 mm, the patent prints 14.69 mm: the indices are printed
  with two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
