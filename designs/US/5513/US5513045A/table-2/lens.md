# Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75

- lens: US5513045A/table-2
- source: US5513045A
- example: Table 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 0.75
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and 1 aspheric surface. The focal length is 6.2 mm at f/0.75, with a half field of
34.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.129 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 14.011 | 5.65 | air |  |
| 3 | -62.988 | 1.3 | 1.56873 / 63.1 | element 2 |
| 4 | 33.22 | 1.37 | air |  |
| 5 | 149.53 | 4.34 | 1.84666 / 23.8 | element 3 |
| 6 | -24.658 | 0.1 | air |  |
| 7 | 13.545 | 4.7 | 1.84666 / 23.8 | element 4 |
| 8 | 7.461 | 16.95 | air |  |
| 9 | -50.944 | 6.14 | 1.7432 / 49.3 | element 5, asphere |
| 10 | -15.982 | 0.1 | air |  |
| 11 | 62.553 | 1.5 | 1.84666 / 23.9 | element 6 |
| 12 | 12.817 | 9.03 | 1.7725 / 49.6 | element 7 |
| 13 | -58.213 | 0.1 | air |  |
| 14 | 14.475 | 7.17 | 1.6516 / 58.5 | element 8 |
| 15 | 108.754 | 4.55 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 | plate |
| 17 | infinity | 0.003476189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.8641E-05 | 8.6364E-08 | -4.3924E-10 | 1.05E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm in the long space between the front group (four lenses) and the rear
  group, surfaces 8 and 9, and does not print its distance.
- The image lies on the back of the last block (surface 17), a window or filter in front of the
  picture tube or sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
