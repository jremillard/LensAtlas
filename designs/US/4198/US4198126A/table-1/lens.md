# Zoom lens, 15 elements, 75 to 200 mm, f/4

- lens: US4198126A/table-1
- source: US4198126A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 75 to 200
- f_number: 4
- half_field_deg: 16 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system capable of
macrophotography". It has 15 elements with spherical surfaces only. The focal length is 75 to 200 mm
at f/4, with a half field of 16 to 6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 75 | 4 | 16 | 4.8 | 39.1 | 3.9 | 41.01826 |
| 2 | 200 | 4 | 6 | 43 | 3.3 | 1.5 | 40.02578 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7 | 5.6 | 1.5176 / 53.5 | element 1 |
| 2 | 735.6 | 0.1 | air |  |
| 3 | 102.8 | 1.7 | 1.7545 / 32.8 | element 2 |
| 4 | 46 | 7.1 | 1.6031 / 60.7 | element 3 |
| 5 | 1546 | d5 | air |  |
| 6 | 124.3 | 1.2 | 1.72 / 50.2 | element 4 |
| 7 | 41 | 5.7 | air |  |
| 8 | -44.9 | 1.5 | 1.6 / 64.4 | element 5 |
| 9 | 44.3 | 3.2 | 1.7847 / 25.8 | element 6 |
| 10 | 285.3 | d10 | air |  |
| 11 | -128 | 1.9 | 1.6057 / 37.8 | element 7 |
| 12 | 88.5 | 1.8 | 1.744 / 45 | element 8 |
| 13 | 245.4 | d13 | air |  |
| 14 | infinity | 2.8 | 1.4875 / 70.2 | element 9 |
| 15 | -66.9 | 0.1 | air |  |
| 16 | 113.7 | 2.6 | 1.4875 / 70.2 | element 10 |
| 17 | -238.7 | 0.1 | air |  |
| 18 | 34.5 | 7 | 1.4875 / 70.2 | element 11 |
| 19 | -65.6 | 2.7 | 1.7569 / 31.8 | element 12 |
| 20 | -1115 | 42.3 | air |  |
| 21 | 163.2 | 5.2 | 1.5168 / 64 | element 13 |
| 22 | -171.4 | 3.9 | air |  |
| 23 | -22.5 | 1.5 | 1.7352 / 40.9 | element 14 |
| 24 | 531.5 | 3.9 | air |  |
| 25 | 118 | 6 | 1.62 / 36.3 | element 15 |
| 26 | -42.1 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75 | mm | 8.5 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 8.5 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 75 to 200 are round numbers. The table gives 76.3 to 191.7.
- The image moves by 1.0 mm from one end of the zoom range to the other. A misprint in the front
  part is likely; no single change solves it well enough to be sure. The claims print the same
  numbers.
- The settings for close-up pictures are not read here.
- The table was read by an AI from the text of the patent and traced before it was taken.
