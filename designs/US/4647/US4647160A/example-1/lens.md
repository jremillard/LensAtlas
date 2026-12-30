# Wide-angle zoom lens, 9 elements, 100 to 189 mm, f/4 to 4.5

- lens: US4647160A/example-1
- source: US4647160A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 189
- f_number: 4 to 4.5
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon with a negative group in front, a positive one behind it that moves,
and a fixed weak negative group. 9 elements, all surfaces spherical. All lengths are scaled to a
shortest focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 65.1762 | 4.1667 | 109.1814 |
| 2 | 139 | not given | not given | 27.5967 | 26.4948 | 109.1812 |
| 3 | 189 | 4.5 | 17.65 | 2.0509 | 55.1514 | 109.1846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.39 | 4.31 | 1.69680 / 55.5 | element 1 |
| 2 | 45.34 | 21.7 | air |  |
| 3 | -328.65 | 3.75 | 1.69680 / 55.5 | element 2 |
| 4 | 252.09 | 1.12 | air |  |
| 5 | 67.23 | 7.42 | 1.75520 / 27.5 | element 3 |
| 6 | 103.13 | d6 | air |  |
| 7 | 83.86 | 8.39 | 1.69680 / 55.5 | element 4 |
| 8 | -288.84 | 5.56 | air |  |
| 9 | 46.77 | 11.62 | 1.59551 / 39.2 | element 5 |
| 10 | -243.86 | 2.5 | 1.80518 / 25.4 | element 6 |
| 11 | 146.6 | 2.2 | air |  |
| 12 | -638.19 | 6.95 | 1.80518 / 25.4 | element 7 |
| 13 | 43.96 | 11.3 | air |  |
| 14 | 182.85 | 6.93 | 1.67270 / 32.1 | element 8 |
| 15 | -90.59 | d15 | air |  |
| 16 | 133.5 | 4.17 | 1.48749 / 70.1 | element 9 |
| 17 | 93.05 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of example 1 in text.md |
| f_2 | focal length | position 2 | 139 | mm | 0.556 | printed | table of example 1 in text.md |
| f_3 | focal length | position 3 | 189 | mm | 0.756 | printed | table of example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness behind surface 5 is printed as "I" instead of "D5".
- The printed focal lengths of the first and the third group (-132.11 and -652.02 mm) follow from
  the table to about four digits. The focal length at the long end is 0.1 percent shorter than
  printed, as in the other examples.
- Stop: the text prefers a place inside or next to the second unit, which begins with surface 7. It
  gives no distance.
- The patent does not print the distance of the image. The last thickness is calculated: 109.181,
  109.181, 109.185 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
