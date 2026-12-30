# Wide-angle projection lens, 13.94 mm, f/1.5

- lens: US8373935B2/embodiment-9
- source: US8373935B2
- example: Embodiment 9 (Tables 17 and 18), in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.94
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
- Stop: 7.9165 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47 | 2.5 | 1.49 / 57.44 | element 1, asphere |
| 2 | 12.65 | 10.507 | air | asphere |
| 3 | -17.621 | 1.752 | 1.73 / 28.53 | element 2 |
| 4 | 62.17 | 1.595 | air |  |
| 5 | 565.413 | 6.463 | 1.83 / 37.3 | element 3 |
| 6 | -24.2 | 0.101 | air |  |
| 7 | 22.308 | 5.578 | 1.83 / 37.3 | element 4 |
| 8 | 286.069 | 15.833 | air |  |
| 9 | -14.826 | 1.106 | 1.76 / 26.52 | element 5 |
| 10 | 19.452 | 4.094 | 1.49 / 70.41 | element 6 |
| 11 | -305.582 | 0.1 | air |  |
| 12 | 76.039 | 5.301 | 1.77 / 49.62 | element 7 |
| 13 | -25.066 | 0.1 | air |  |
| 14 | 27.377 | 7.458 | 1.5 / 81.61 | element 8 |
| 15 | -33.686 | 0.943 | air |  |
| 16 | 48.611 | 3.209 | 1.53 / 56.04 | element 9, asphere |
| 17 | 3223.278 | 2.482 | air | asphere |
| 18 | infinity | 14 | 1.52 / 64.17 | prism of the projector |
| 19 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.723E-05 | -1.602E-07 | 5.722E-10 | 1.425E-12 | -1.652E-14 | 4.283E-17 |
| 2 | 0 | -1.039E-05 | -2.77E-07 | -1.032E-09 | 3.848E-12 | -2.588E-14 | -2.657E-16 |
| 16 | 0 | -3.821E-05 | -2.448E-07 | -1.757E-09 | 1.079E-11 | 0 | 0 |
| 17 | 0 | 1.306E-06 | -3.618E-07 | -5.955E-10 | 8.187E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.94 | mm | 0.079 | printed | lens table of the text behind Table 18 |
| bf | paraxial image distance from the last surface |  | 2 | mm | 1 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The focal length of the table is 13.88 mm, the patent prints 13.94 mm: the indices are printed
  with two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
