# Zoom lens, 11 elements, 1 to 12.05 mm, f/1.85 to 2.51

- lens: US5739961A/example-14
- source: US5739961A
- example: Example 14 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.05
- f_number: 1.85 to 2.51
- half_field_deg: 33 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 1 to 12.05 mm at f/1.85 to 2.51, with a half field of 33 to 3.1
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33 | 0.16 | 4.4 | 1.98 | 1.573717 |
| 2 | 3.31 | not given | not given | 2.68 | 1.88 | 0.97 | 2.583255 |
| 3 | 12.05 | 2.51 | 3.1 | 4.36 | 0.2 | 1.27 | 2.282895 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.67 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 5.347 | 1.36 | 1.51633 / 64.2 | element 2 |
| 3 | -19.569 | 0.04 | air |  |
| 4 | 4.738 | 0.7 | 1.72 / 50.3 | element 3 |
| 5 | 17.689 | d5 | air |  |
| 6 | 12.908 | 0.16 | 1.7725 / 49.6 | element 4 |
| 7 | 1.174 | 0.6 | air |  |
| 8 | -2.249 | 0.14 | 1.6968 / 55.5 | element 5 |
| 9 | 2.823 | 0.06 | air |  |
| 10 | 2.539 | 0.45 | 1.84666 / 23.8 | element 6 |
| 11 | -29.012 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.647 | 0.61 | 1.51742 / 52.4 | element 7 |
| 14 | -3.964 | 0.22 | air |  |
| 15 | -2.404 | 0.2 | 1.7725 / 49.6 | element 8 |
| 16 | -3.176 | d16 | air |  |
| 17 | 4.592 | 0.16 | 1.84666 / 23.8 | element 9 |
| 18 | 2.128 | 0.71 | 1.51633 / 64.2 | element 10 |
| 19 | -6.021 | 0.03 | air |  |
| 20 | 5.369 | 0.51 | 1.51633 / 64.2 | element 11 |
| 21 | -15.987 | 1.01 | air |  |
| 22 | infinity | 1.01 | 1.51633 / 64.2 | filter or cover plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 3.31 | mm | 0.0132 | printed | Example 14 in text.md |
| f_3 | focal length | position 3 | 12.05 | mm | 0.0482 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Example 26 of the patent is the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
