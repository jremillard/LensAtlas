# Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.33

- lens: US5963378A/example-4
- source: US5963378A
- example: Example 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 2.33
- half_field_deg: 28.05 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 10 mm at f/1.65 to 2.33, with a half field of 28.05 to 3.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.05 | 0.21 | 4.67 | 1.98 | 0.67 | 0.6753162 |
| 2 | 4.88 | not given | not given | 3.72 | 1.16 | 1.33 | 1.32 | 0.6742654 |
| 3 | 10 | 2.33 | 3.05 | 4.71 | 0.17 | 1.98 | 0.67 | 0.6789189 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.685 | 0.2 | 1.84666 / 23.8 | element 1 |
| 2 | 5.675 | 0.83 | 1.603112 / 60.7 | element 2 |
| 3 | -33.085 | 0.03 | air |  |
| 4 | 4.668 | 0.47 | 1.712995 / 53.8 | element 3 |
| 5 | 11.792 | d5 | air |  |
| 6 | 6.964 | 0.1 | 1.882997 / 40.8 | element 4 |
| 7 | 1.263 | 0.47 | air |  |
| 8 | -3.174 | 0.1 | 1.882997 / 40.8 | element 5 |
| 9 | 8.392 | 0.12 | air |  |
| 10 | 3.188 | 0.42 | 1.84666 / 23.8 | element 6 |
| 11 | -3.671 | 0.05 | air |  |
| 12 | -2.708 | 0.1 | 1.772499 / 49.6 | element 7 |
| 13 | -9.576 | d13 | air |  |
| 14 | infinity | 0.33 | air | stop |
| 15 | 8.699 | 0.13 | 1.603112 / 60.7 | element 8 |
| 16 | 3.003 | 0.5 | air |  |
| 17 | 3.874 | 0.97 | 1.60342 / 38 | element 9 |
| 18 | -2.061 | 0.15 | 1.834807 / 42.7 | element 10 |
| 19 | -5.583 | d19 | air |  |
| 20 | -4.652 | 0.33 | 1.51633 / 64.2 | element 11 |
| 21 | -2.964 | 0.03 | air |  |
| 22 | 7.735 | 0.15 | 1.84666 / 23.8 | element 12 |
| 23 | 2.649 | 0.75 | 1.48749 / 70.2 | element 13 |
| 24 | -10.873 | 0.02 | air |  |
| 25 | 3.494 | 0.5 | 1.51633 / 64.2 | element 14 |
| 26 | -29.431 | d26 | air |  |
| 27 | infinity | 0.42 | 1.51633 / 64.2 | filter and prism block |
| 28 | infinity | 4 | 1.60342 / 38 | filter and prism block |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 4.88 | mm | 0.0195 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the space in front of the last moving group is printed for the middle position. The space
  behind it is calculated: the group moves towards the front by the same amount.
- D23 is printed as "&.75" and read as 0.75.
- The table was read by an AI from the text of the patent and traced before it was taken.
