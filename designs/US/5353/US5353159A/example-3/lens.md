# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.65 to 7.9

- lens: US5353159A/example-3
- source: US5353159A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.65 to 7.9
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and 1 aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.65 to 7.9, with a
half field of 30.85 to 17.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.85 | 3.5 | 7.772 | 7 |
| 2 | 49.5 | 6 | 23.6 | 6.683 | 4.588 | 16.546 |
| 3 | 67.55 | 7.9 | 17.75 | 9.164 | 2.108 | 29.388 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.891 | 1.6338 | 1.80518 / 25.43 | element 1 |
| 2 | 9.968 | 3.3742 | 1.48749 / 70.2 | element 2 |
| 3 | 20.7379 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -10.9532 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -32.2733 | 1.9483 | air |  |
| 7 | 301.7936 | 2.3 | 1.6398 / 34.48 | element 4 |
| 8 | -18.2529 | 0.5079 | air |  |
| 9 | 31.8888 | 1.0004 | 1.80518 / 25.43 | element 5 |
| 10 | 15.0727 | 4.2059 | 1.60729 / 59.38 | element 6 |
| 11 | -28.873 | d11 | air | asphere |
| 12 | -15.9181 | 2.326 | 1.6398 / 34.48 | element 7 |
| 13 | -13.0578 | 0.2 | air |  |
| 14 | -26.6001 | 1.4 | 1.7725 / 49.66 | element 8 |
| 15 | -284.8814 | 4.3 | air |  |
| 16 | -14.7071 | 1.7 | 1.72916 / 54.68 | element 9 |
| 17 | -42.5091 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.1972E-05 | -2.5313E-08 | 4.2076E-09 | -4.3544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.2172 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.546 | mm | 0.297 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 29.388 | mm | 0.4053 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The text does not print the radius of surface 11. -28.873 is calculated: with it the printed focal
  lengths and image distances of all three positions follow, and the printed focal length of the group.
