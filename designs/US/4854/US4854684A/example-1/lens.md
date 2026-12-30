# Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45

- lens: US4854684A/example-1
- source: US4854684A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.85
- f_number: 1.45
- half_field_deg: 23.25 to 8.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 to 2.85 mm at f/1.45, with a half field of 23.25 to
8.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d5 | d10 | d11 | d13 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 23.25 | 0.21 | 1.4 | 0.25 | 0.38 | 0.5534904 |
| 2 | 1.67 | not given | 0.91 | 0.71 | 0.54 | 0.09 | 0.5502834 |
| 3 | 2.85 | 8.6 | 1.33 | 0.28 | 0.25 | 0.38 | 0.5523833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.712 | 0.13 | 1.80518 / 25.4 | element 1 |
| 2 | 2.88 | 0.63 | 1.51633 / 64.1 | element 2 |
| 3 | -9.387 | 0.02 | air |  |
| 4 | 2.578 | 0.41 | 1.63854 / 55.4 | element 3 |
| 5 | 21.693 | d5 | air |  |
| 6 | -18.98 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.118 | 0.25 | air |  |
| 8 | -1.467 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.467 | 0.19 | 1.84666 / 23.9 | element 6 |
| 10 | 5.221 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.47 | 0.18 | 1.65844 / 50.9 | element 7 |
| 13 | -3.255 | d13 | air |  |
| 14 | 1.437 | 0.31 | 1.65844 / 50.9 | element 8 |
| 15 | -5.882 | 0.03 | air |  |
| 16 | -2.948 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 3.417 | 0.72 | air |  |
| 18 | 7.464 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.629 | 0.09 | air |  |
| 20 | 3.466 | 0.3 | 1.60311 / 60.7 | element 11 |
| 21 | -2.293 | 0.02 | air |  |
| 22 | 1.55 | 0.33 | 1.6968 / 55.5 | element 12 |
| 23 | -22.108 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 1.67 | mm | 0.00668 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 2.85 | mm | 0.0114 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the space d10 at position 1 is 1.4, the patent
  text has 0.40. The sum of the spaces d5 and d10 is 1.61 at the other two positions. With 1.40 it
  is the same here, and the printed focal length follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
