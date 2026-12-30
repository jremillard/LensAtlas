# Zoom lens, 11 elements, 28.95 to 68.19 mm, f/3.6 to 4.63

- lens: US5267084A/example-4
- source: US5267084A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 68.19
- f_number: 3.6 to 4.63
- half_field_deg: 38.46 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact, fast zoom lens system". It has 11
elements and 1 aspheric surface. The focal length is 28.95 to 68.19 mm at f/3.6 to 4.63, with a half
field of 38.46 to 17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.95 | 3.6 | 38.46 | 3 | 15.249 | 6.64 |
| 2 | 44.32 | 4.1 | 25.29 | 14.614 | 7.588 | 21.74 |
| 3 | 68.19 | 4.63 | 17 | 24.952 | 1.614 | 42.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -800 | 2.3 | 1.834 / 37.16 | element 1 |
| 2 | 32.873 | 2.164 | air |  |
| 3 | 36.376 | 5.327 | 1.51633 / 64.15 | element 2 |
| 4 | 7892.397 | 0.2 | air |  |
| 5 | 46.254 | 5.68 | 1.6223 / 53.2 | element 3 |
| 6 | -97.767 | d6 | air |  |
| 7 | -76.115 | 1.3 | 1.72916 / 54.68 | element 4 |
| 8 | 14.973 | 3.315 | air |  |
| 9 | 22.917 | 3.6 | 1.76182 / 26.52 | element 5 |
| 10 | -58.481 | 3 | air |  |
| 11 | infinity | 6.608 | air | stop |
| 12 | -26.43 | 1.214 | 1.78472 / 25.68 | element 6 |
| 13 | 22.375 | 5.341 | 1.58913 / 61.18 | element 7 |
| 14 | -23.179 | 0.2 | air | asphere |
| 15 | 69.729 | 6.291 | 1.56873 / 63.16 | element 8 |
| 16 | -19.592 | d16 | air |  |
| 17 | -46.811 | 3.5 | 1.80518 / 25.43 | element 9 |
| 18 | -27.29 | 0.2 | air |  |
| 19 | -83.026 | 1.88 | 1.7725 / 49.66 | element 10 |
| 20 | 334.95 | 6.427 | air |  |
| 21 | -19.299 | 2.1 | 1.72916 / 54.68 | element 11 |
| 22 | -112.63 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 2.2122E-05 | 7.3888E-08 | 4.4143E-10 | 2.0132E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.64 | mm | 0.1737 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 44.32 | mm | 0.177 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.74 | mm | 0.26592 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 68.19 | mm | 0.273 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 42.66 | mm | 0.40914 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 13 is 22.375, the patent
  text has 23.375. With this number the printed focal lengths and back focuses follow at all
  positions.
- The term A10 of surface 14 is +2.0132E-12, the patent text has -2.0132E-12. With the plus sign the
  point on the axis is sharp up to the edge of the pupil at all three positions; with the printed
  sign the outermost rays miss by 1.7 mm at position 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
