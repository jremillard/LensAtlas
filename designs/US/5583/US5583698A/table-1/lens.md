# Zoom lens, 10 elements, 4.06 to 40.337 mm, f/1.844 to 2.391

- lens: US5583698A/table-1
- source: US5583698A
- example: Table 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.06 to 40.337
- f_number: 1.844 to 2.391
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Aspherical zoom lens". It
has 10 elements and 3 aspheric surfaces. The focal length is 4.06 to 40.337 mm at f/1.844 to 2.391.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.06 | 1.844 | 0.7 | 13.549 | 4.75 | 1 | 2.014312 |
| 2 | 19.349 | 2.214 | 9.105 | 5.145 | 1.808 | 3.942 | 2.028892 |
| 3 | 40.337 | 2.391 | 11.771 | 2.478 | 4.75 | 1 | 2.012712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.885 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 14.144 | 4.8 | 1.58913 / 61 | element 2 |
| 3 | -77.082 | 0.1 | air |  |
| 4 | 12.763 | 2.2 | 1.60311 / 60.7 | element 3 |
| 5 | 21.082 | d5 | air |  |
| 6 | 21.082 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 4.444 | 2.3 | air |  |
| 8 | -5.566 | 0.7 | 1.66547 / 55.2 | element 5 |
| 9 | 5.566 | 2 | 1.79925 / 24.5 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 13.761 | 1.65 | 1.5145 / 63.1 | element 7, asphere |
| 12 | -47.027 | d12 | air | asphere |
| 13 | -19.076 | 0.6 | 1.84666 / 23.9 | element 8 |
| 14 | 33.837 | 1.9 | 1.5145 / 63.1 | element 9 |
| 15 | -11.434 | 0.1 | air | asphere |
| 16 | 19.578 | 2.8 | 1.51633 / 64.1 | element 10 |
| 17 | -9.71 | d17 | air |  |
| 18 | infinity | 12 | 1.58913 / 61 | plate |
| 19 | infinity | 3.7 | 1.51633 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.273356 | -6.83552E-05 | -3.04075E-05 | -1.14272E-07 | 1.71387E-08 |
| 12 | 0 | 2.11932E-04 | -3.5612E-05 | 2.39333E-07 | 3.2246E-09 |
| 15 | -2.60011 | 9.68446E-05 | 8.12275E-06 | -1.23352E-08 | 1.02777E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.06 | mm | 0.0162 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 19.349 | mm | 0.0774 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 40.337 | mm | 0.161 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first two values of d10 are printed as 11.948 and 3.544. Used here: 13.549 and 5.145. The
  first and third group do not move, so d5 + d10 must be constant; the telephoto values give the
  sum. With it all three focal lengths fit within 0.02 % and the image stays in place; as printed
  they are 9 and 17 % off.
- The zoom distances are those for a distant object (table 3); tables 4 and 5 give them for 2 m and
  1 m.
- The table was read by an AI from the text of the patent and traced before it was taken.
