# Zoom lens, 13 elements, 100 to 204.96 mm, f/4 to 4.5

- lens: US4687302A/example-4
- source: US4687302A
- example: Example 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 204.96
- f_number: 4 to 4.5
- half_field_deg: 37.15 to 20.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 100 to 204.96 mm at f/4 to 4.5, with a half field of 37.15 to
20.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 37.15 | 100.5197 | 9.5655 | 6.3468 | 126.4774 |
| 2 | 160.05 | not given | not given | 32.3461 | 17.4659 | 66.2525 | 126.4911 |
| 3 | 204.96 | 4.5 | 20.3 | 7.37 | 23.4702 | 111.7809 | 126.5071 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 311.49 | 8.05 | 1.72 / 43.7 | element 1 |
| 2 | 88.65 | 23.54 | air |  |
| 3 | -680.58 | 13.3 | 1.61293 / 37 | element 2 |
| 4 | -159.47 | 1.47 | air |  |
| 5 | -385.75 | 6.58 | 1.7725 / 49.6 | element 3 |
| 6 | 98.56 | 10.75 | 1.71736 / 29.5 | element 4 |
| 7 | 121.31 | 20.69 | air |  |
| 8 | 131.36 | 14.01 | 1.64769 / 33.8 | element 5 |
| 9 | 838.07 | d9 | air |  |
| 10 | 185.27 | 10.5 | 1.6935 / 53.2 | element 6 |
| 11 | -1228.02 | 5.6 | air |  |
| 12 | infinity | 1.75 | air | stop |
| 13 | 86.16 | 8.5 | 1.60729 / 49.2 | element 7 |
| 14 | 214.69 | 3.54 | air |  |
| 15 | 102.55 | 19.49 | 1.61484 / 51.2 | element 8 |
| 16 | 235.12 | 2.87 | air |  |
| 17 | -1196.75 | 15.78 | 1.84666 / 23.9 | element 9 |
| 18 | 65.5 | 5.11 | air |  |
| 19 | -340.73 | 5.97 | 1.63636 / 35.4 | element 10 |
| 20 | -98.55 | d20 | air |  |
| 21 | 371.07 | 7 | 1.62588 / 35.7 | element 11 |
| 22 | 509.08 | 7 | 1.53113 / 62.4 | element 12 |
| 23 | 3500.11 | d23 | air |  |
| 24 | -918.24 | 10.5 | 1.497 / 81.6 | element 13 |
| 25 | -260.79 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 160.05 | mm | 0.64 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 204.96 | mm | 0.82 | printed | Example 4 in text.md |
| f_I | focal length of lens group 1 |  | -157.24 | mm | 0.629 | printed | component focal lengths below the table, text.md |
| f_II | focal length of lens group 2 |  | 155.07 | mm | 0.62 | printed | component focal lengths below the table, text.md |
| f_III | focal length of lens group 3 |  | 739.47 | mm | 2.96 | printed | component focal lengths below the table, text.md |
| f_IV | focal length of lens group 4 |  | 729.02 | mm | 2.92 | printed | component focal lengths below the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full field is printed as "40.6 to 74.3 degrees"; the larger one belongs to the short focal
  length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.047 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
