# Zoom lens, 11 elements, 39.5 to 136.9 mm, f/3.8 to 10.5

- lens: US5566026A/table-1
- source: US5566026A
- example: Table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 136.9
- f_number: 3.8 to 10.5
- half_field_deg: 28.9 to 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 39.5 to 136.9 mm at f/3.8 to 10.5, with a half
field of 28.9 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.5 | 3.8 | 28.9 | 3.02 | 13.824 | 8.492 |
| 2 | 80 | 6.7 | 14.8 | 10.069 | 6.775 | 32.25 |
| 3 | 136.9 | 10.5 | 8.9 | 13.47 | 3.374 | 64.928 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.452 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | -65.659 | 0.15 | air |  |
| 3 | 94.014 | 2.4 | 1.497 / 81.61 | element 2 |
| 4 | 37078.444 | 0.15 | air |  |
| 5 | 47.876 | 3.9 | 1.497 / 81.61 | element 3 |
| 6 | -51.426 | d6 | air |  |
| 7 | -25.378 | 1 | 1.7725 / 49.62 | element 4 |
| 8 | 15.454 | 3.86 | 1.72825 / 28.32 | element 5 |
| 9 | -61.544 | 7.89 | air |  |
| 10 | 85.933 | 4.25 | 1.48749 / 70.44 | element 6 |
| 11 | -11.816 | 1.2 | 1.84666 / 23.83 | element 7 |
| 12 | -21.172 | 0.15 | air |  |
| 13 | 74.806 | 2.65 | 1.497 / 81.61 | element 8 |
| 14 | -26.927 | d14 | air |  |
| 15 | -174.349 | 3.29 | 1.80518 / 25.46 | element 9 |
| 16 | -20.267 | 0.15 | air |  |
| 17 | -28.027 | 1.2 | 1.7725 / 49.62 | element 10 |
| 18 | 74.906 | 4.31 | air |  |
| 19 | -13.028 | 1.5 | 1.7725 / 49.62 | element 11 |
| 20 | -84.078 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.492 | mm | 0.237 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.25 | mm | 0.48 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 136.9 | mm | 0.548 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.928 | mm | 0.8214 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop right behind the second lens group (surface 14), between the
  second and the third group, and does not print its distance.
- The columns of the table are shifted against each other: thickness and index stand in the line of
  the surface behind the glass. Here they are counted by their numbers (d1 is the space behind r1).
- The table was read by an AI from the text of the patent and traced before it was taken.
