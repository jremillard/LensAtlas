# Zoom lens, 8 elements, 4.51243 to 12.89908 mm, f/2.5234 to 4.5401

- lens: US6785056B2/example-3
- source: US6785056B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51243 to 12.89908
- f_number: 2.5234 to 4.5401
- half_field_deg: 29 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is 4.51243 to
12.89908 mm at f/2.5234 to 4.5401, with a half field of 29 to 11 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.51243 | 2.5234 | 29 | 13.45457 | 1.62026 | 1.2 |
| 2 | 8.69332 | 3.5716 | 16.05 | 4.7596 | 8.97143 | 0.6 |
| 3 | 12.89908 | 4.5401 | 11 | 1.5 | 15.03122 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1351 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.9538 | 2.1 | air |  |
| 3 | -147.9609 | 1.1 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 74.8539 | 0.2 | air |  |
| 5 | 11.5684 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 20.812 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 6.3335 | 1.7 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -20.9376 | 0.2 | air |  |
| 10 | 14.9502 | 1.5 | 1.7725 / 49.6 | element 5 |
| 11 | -40.4131 | 0.6 | 1.84666 / 23.78 | element 6 |
| 12 | 4.4044 | d12 | air |  |
| 13 | -27.9946 | 1.5 | 1.48749 / 70.23 | element 7 |
| 14 | -11.0236 | d14 | air |  |
| 15 | 7.2319 | 1.5 | 1.58913 / 61.14 | element 8, asphere |
| 16 | 50 | 0.5 | air |  |
| 17 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.2055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.6426E-04 | -1.8014E-05 | 7.85E-07 |
| 8 | 0 | -7.7896E-04 | 5.8597E-06 | -1.6485E-06 |
| 15 | 0 | -3.5866E-04 | 2.0215E-05 | -6.7754E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51243 | mm | 0.018 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.69332 | mm | 0.0348 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.89908 | mm | 0.0516 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2055 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2055 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2055 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent also prints the spaces for an object at 20 cm. They are not in the table here.
