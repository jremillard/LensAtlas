# Zoom lens, 11 elements, 39.5 to 136 mm, f/4 to 10.8

- lens: US5566026A/table-3
- source: US5566026A
- example: Table 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 136
- f_number: 4 to 10.8
- half_field_deg: 28.9 to 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 39.5 to 136 mm at f/4 to 10.8, with a half field
of 28.9 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.5 | 4 | 28.9 | 3.808 | 9.395 | 8.502 |
| 2 | 80 | 6.9 | 14.8 | 9.423 | 3.78 | 30.074 |
| 3 | 136 | 10.8 | 8.9 | 12.203 | 1 | 59.006 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.509 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | -49.004 | 0.15 | air |  |
| 3 | -64.874 | 3.6 | 1.497 / 81.61 | element 2 |
| 4 | -24.98 | 0.15 | air |  |
| 5 | 29.518 | 3.7 | 1.497 / 81.61 | element 3 |
| 6 | -116.064 | d6 | air |  |
| 7 | -29.79 | 1 | 1.7725 / 49.62 | element 4 |
| 8 | 12.022 | 3 | 1.74077 / 27.76 | element 5 |
| 9 | -176.144 | 9.75 | air |  |
| 10 | 47.826 | 2.65 | 1.497 / 81.61 | element 6 |
| 11 | -80.926 | 0.15 | air |  |
| 12 | 44.171 | 4.25 | 1.51728 / 69.68 | element 7 |
| 13 | -10.227 | 1.2 | 1.84666 / 23.83 | element 8 |
| 14 | -16.557 | d14 | air |  |
| 15 | -44.973 | 3.21 | 1.80518 / 25.46 | element 9 |
| 16 | -16.78 | 0.15 | air |  |
| 17 | -23.23 | 1.2 | 1.7725 / 49.62 | element 10 |
| 18 | 93.346 | 4.9 | air |  |
| 19 | -11.412 | 1.5 | 1.7725 / 49.62 | element 11 |
| 20 | -43.98 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.502 | mm | 0.237 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.074 | mm | 0.48 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.006 | mm | 0.816 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop between the two parts of the second lens group, surfaces 9 and 10,
  and does not print its distance.
- The columns of the table are shifted against each other: thickness and index stand in the line of
  the surface behind the glass. Here they are counted by their numbers (d1 is the space behind r1).
- Index n7 is printed in the line of d11 (0.150 mm). It belongs to d12 (4.250 mm), as in table 1;
  then all focal lengths and back focuses follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
