# Zoom lens, 8 elements, 36.2 to 67.55 mm, f/4.64 to 7.86

- lens: US5353159A/example-1
- source: US5353159A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.64 to 7.86
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 8 elements and 1 aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.64 to 7.86, with
a half field of 30.85 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.64 | 30.85 | 3.5 | 10.086 | 7 |
| 2 | 49.5 | 6 | 23.6 | 7.196 | 6.39 | 17.118 |
| 3 | 67.55 | 7.86 | 17.75 | 10.086 | 3.5 | 30.713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4535 | 1.9349 | 1.80518 / 25.43 | element 1 |
| 2 | 10.4525 | 2.741 | 1.48749 / 70.2 | element 2 |
| 3 | 21.0871 | d3 | air |  |
| 4 | infinity | 2.3438 | air | stop |
| 5 | -8.7803 | 1.058 | 1.51742 / 52.41 | element 3 |
| 6 | -15.6134 | 1.7311 | air |  |
| 7 | 252.6154 | 3.2268 | 1.48749 / 70.2 | element 4 |
| 8 | -12.5422 | 0.2 | air |  |
| 9 | 84.0043 | 1.9091 | 1.56384 / 60.69 | element 5 |
| 10 | -50.4845 | d10 | air | asphere |
| 11 | -17.7233 | 2.2 | 1.6398 / 34.48 | element 6 |
| 12 | -15.4587 | 0.2 | air |  |
| 13 | -30.3087 | 1.4124 | 1.7725 / 49.66 | element 7 |
| 14 | -478.5832 | 3.5 | air |  |
| 15 | -22.2136 | 1.716 | 1.72916 / 54.68 | element 8 |
| 16 | -102.7414 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.2867E-05 | -2.7145E-08 | 4.2421E-09 | -5.7314E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.2172 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.118 | mm | 0.297 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 30.713 | mm | 0.4053 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the index of element 1, only its Abbe number 25.43 is left. Taken
  as 1.80518, as in examples 2, 3 and 4, where the same Abbe number stands. With it all printed
  focal lengths, back focus and the focal lengths of the three lens groups follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
