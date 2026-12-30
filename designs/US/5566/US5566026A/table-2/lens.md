# Zoom lens, 11 elements, 39.5 to 130 mm, f/3.9 to 10

- lens: US5566026A/table-2
- source: US5566026A
- example: Table 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 130
- f_number: 3.9 to 10
- half_field_deg: 28.2 to 9.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 39.5 to 130 mm at f/3.9 to 10, with a half field
of 28.2 to 9.2 degrees. The table gives 3 positions.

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
| 1 | 39.5 | 3.9 | 28.2 | 3.067 | 9.769 | 8.5 |
| 2 | 80 | 6.7 | 14.6 | 9.09 | 3.746 | 30.54 |
| 3 | 130 | 10 | 9.2 | 11.836 | 1 | 56.995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.472 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | -105.785 | 0.15 | air |  |
| 3 | 85.583 | 2.6 | 1.497 / 81.61 | element 2 |
| 4 | -133.005 | 0.15 | air |  |
| 5 | 41.913 | 3.7 | 1.497 / 81.61 | element 3 |
| 6 | -64.302 | d6 | air |  |
| 7 | -25.216 | 1 | 1.7725 / 49.62 | element 4 |
| 8 | 14.911 | 3 | 1.69895 / 30.05 | element 5 |
| 9 | -74.331 | 9.71 | air |  |
| 10 | 40.637 | 2.65 | 1.48749 / 70.44 | element 6 |
| 11 | -29.525 | 0.15 | air |  |
| 12 | 83.27 | 4.25 | 1.48749 / 70.44 | element 7 |
| 13 | -11.927 | 1.2 | 1.84666 / 23.83 | element 8 |
| 14 | -19.73 | d14 | air |  |
| 15 | -47.721 | 3.11 | 1.80518 / 25.46 | element 9 |
| 16 | -18.417 | 0.15 | air |  |
| 17 | -25.781 | 1.2 | 1.64 / 60.15 | element 10 |
| 18 | 69.2 | 4.95 | air |  |
| 19 | -12.485 | 1.5 | 1.7725 / 49.62 | element 11 |
| 20 | -71.822 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.237 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.54 | mm | 0.48 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.995 | mm | 0.78 | printed | Table 2 in text.md |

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
