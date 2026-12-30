# Zoom lens, 13 elements, 100 to 288.3 mm, f/4 to 4.5

- lens: US4509833A/example-6
- source: US4509833A
- example: Example 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 288.3
- f_number: 4 to 4.5
- half_field_deg: 37 to 14.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 13 elements with spherical surfaces only. The focal length is 100 to 288.3 mm at f/4
to 4.5, with a half field of 37 to 14.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d26 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 37 | 161.05 | 3.47 | 132.8744 |
| 2 | 191.4 | not given | not given | 44.81 | 25.91 | 174.5732 |
| 3 | 288.3 | 4.5 | 14.65 | 1.88 | 48.84 | 217.1664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 598.17 | 16.52 | 1.60311 / 60.7 | element 1 |
| 2 | -2590.27 | 0.52 | air |  |
| 3 | 348.33 | 5.23 | 1.7725 / 46.6 | element 2 |
| 4 | 75.24 | 28.92 | air |  |
| 5 | 929.78 | 5.23 | 1.7725 / 49.6 | element 3 |
| 6 | 341.16 | 5.04 | air |  |
| 7 | 1107.87 | 6.97 | 1.6968 / 55.5 | element 4 |
| 8 | 353.53 | 0.57 | air |  |
| 9 | 115.71 | 11.65 | 1.80518 / 25.4 | element 5 |
| 10 | 219.07 | d10 | air |  |
| 11 | 124.97 | 10.29 | 1.7725 / 49.6 | element 6 |
| 12 | 22136.43 | 6.5 | air |  |
| 13 | 102.09 | 11.31 | 1.72 / 50.2 | element 7 |
| 14 | 188.68 | 0.49 | air |  |
| 15 | 89.48 | 9.23 | 1.72 / 50.2 | element 8 |
| 16 | 175.47 | 4.97 | air |  |
| 17 | -873.45 | 6.51 | 1.84666 / 23.9 | element 9 |
| 18 | 66.25 | 11.5 | air |  |
| 19 | 439.7 | 9.95 | 1.63636 / 35.4 | element 10 |
| 20 | -115.73 | d20 | air |  |
| 21 | 957.54 | 6.97 | 1.59551 / 39.2 | element 11 |
| 22 | -3800.13 | 3.48 | air |  |
| 23 | -360.19 | 6.97 | 1.83481 / 42.7 | element 12 |
| 24 | 144.43 | 5.23 | air |  |
| 25 | 210.86 | 10.45 | 1.66755 / 41.9 | element 13 |
| 26 | -265.55 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 191.4 | mm | 0.766 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 288.3 | mm | 1.15 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm within the second lens group (surfaces 11 to 20). The place is
  not printed; surface 16 is a guess.
- The radius of surface 20 is printed as 115.73 without a sign. With -115.73 all three focal lengths
  follow to 0.04 % and the rays are sharp; surface 20 of Example 7 is negative too.
- The table was read by an AI from the text of the patent and traced before it was taken.
