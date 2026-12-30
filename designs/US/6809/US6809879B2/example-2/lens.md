# Zoom lens, 7 elements, 4.52231 to 12.89211 mm, f/2.6761 to 4.5057

- lens: US6809879B2/example-2
- source: US6809879B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52231 to 12.89211
- f_number: 2.6761 to 4.5057
- half_field_deg: 33.2 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.52231 to 12.89211 mm at
f/2.6761 to 4.5057, with a half field of 33.2 to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.52231 | 2.6761 | 33.2 | 12.90902 | 2.53628 | 0.92173 |
| 2 | 8.69266 | 3.6375 | 18.2 | 4.75984 | 8.06111 | 0.58219 |
| 3 | 12.89211 | 4.5057 | 12.4 | 1.5 | 12.76886 | 0.99073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.853 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.9774 | 2 | air | asphere |
| 3 | 7.951 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 13.031 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.7607 | 2 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 10 | 0.7 | 1.84666 / 23.78 | element 4 |
| 8 | 3.0755 | 0.4 | air |  |
| 9 | 7.5308 | 0.7 | 1.8061 / 40.92 | element 5 |
| 10 | 5 | 1.3 | 1.6935 / 53.21 | element 6 |
| 11 | -28.2295 | d11 | air |  |
| 12 | 21.7265 | 1.8 | 1.48749 / 70.23 | element 7 |
| 13 | -13.6621 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.1677E-04 | 8.7136E-06 | -2.1419E-06 |
| 6 | 0 | -9.8304E-04 | 3.1379E-05 | -1.0946E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52231 | mm | 0.0181 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.69266 | mm | 0.0348 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.89211 | mm | 0.0516 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2103 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2103 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2103 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The index of element 9, a filter plate, is printed as 4.54771. All other examples have 1.54771
  there, and only with it the focus falls on the printed image plane at all three positions. The
  number was changed.
