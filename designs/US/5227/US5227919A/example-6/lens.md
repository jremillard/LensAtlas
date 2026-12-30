# Projection zoom lens, 11 elements, 136.87 to 263.27 mm, f/4.3 to 4.6

- lens: US5227919A/example-6
- source: US5227919A
- example: Example 6 in text.md
- type: projection zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 136.87 to 263.27
- f_number: 4.3 to 4.6
- half_field_deg: 21.9 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 136.87 to 263.27 mm at f/4.3 to 4.6, with a half
field of 21.9 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 136.87 | 4.3 | 21.9 | 4.25 | 29.16 | 26.86 | 175.9842 |
| 2 | 196.58 | not given | not given | 25.19 | 15.81 | 11.73 | 183.5047 |
| 3 | 263.27 | 4.6 | 11.8 | 36.46 | 2.97 | 2.99 | 193.8362 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.279 | 3 | 1.85501 / 23.9 | element 1 |
| 2 | 45.082 | 11.04 | 1.70557 / 41.2 | element 2 |
| 3 | 8148.5 | d3 | air |  |
| 4 | 366.559 | 2.2 | 1.71615 / 53.8 | element 3 |
| 5 | 58.609 | 5.12 | air |  |
| 6 | -88.197 | 2.2 | 1.69979 / 55.5 | element 4 |
| 7 | 46.55 | 4.86 | 1.85501 / 23.9 | element 5 |
| 8 | 171.651 | d8 | air |  |
| 9 | 142.71 | 4.82 | 1.69979 / 55.5 | element 6 |
| 10 | -121.323 | 0.2 | air |  |
| 11 | 99.903 | 2.81 | 1.69979 / 55.5 | element 7 |
| 12 | 206.085 | 3.68 | air |  |
| 13 | -77.544 | 2.5 | 1.79191 / 25.7 | element 8 |
| 14 | -176.898 | d14 | air |  |
| 15 | 1136.558 | 2.5 | 1.85501 / 23.9 | element 9 |
| 16 | 130.224 | 2.81 | air |  |
| 17 | 587.439 | 6.49 | 1.69979 / 55.5 | element 10 |
| 18 | -115.698 | 0.2 | air |  |
| 19 | -455.15 | 4.66 | 1.69979 / 55.5 | element 11 |
| 20 | -124.607 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 136.87 | mm | 0.547 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 196.58 | mm | 0.786 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 263.27 | mm | 1.05 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the thickness of surface 8 before the index of the lens in front of it. Read as:
  the lens between surfaces 7 and 8 has the index 1.85501, the space behind surface 8 changes.
- The table was read by an AI from the text of the patent and traced before it was taken.
