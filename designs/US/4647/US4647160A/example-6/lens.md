# Wide-angle zoom lens, 9 elements, 100 to 189 mm, f/4 to 4.5

- lens: US4647160A/example-6
- source: US4647160A
- example: Example 6, in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 71.8061 | 4.1667 | 106.4044 |
| 2 | 150 | not given | not given | 24.8926 | 31.0787 | 106.4075 |
| 3 | 189 | 4.5 | 17.65 | 5.6103 | 51.9624 | 106.4118 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.825 | 4.17 | 1.69680 / 55.5 | element 1 |
| 2 | 42.356 | 14.77 | air |  |
| 3 | -269.874 | 3.33 | 1.69680 / 55.5 | element 2 |
| 4 | 253.751 | 1.2 | air |  |
| 5 | 64.681 | 5.18 | 1.64769 / 33.8 | element 3 |
| 6 | 146.374 | d6 | air |  |
| 7 | 82.793 | 8.55 | 1.65844 / 50.9 | element 4 |
| 8 | -254.758 | 0.42 | air |  |
| 9 | 51.671 | 8.7 | 1.66892 / 45.0 | element 5 |
| 10 | 228.819 | 5.8 | air |  |
| 11 | -292.325 | 10.01 | 1.84666 / 23.9 | element 6 |
| 12 | 43.462 | 12.27 | air |  |
| 13 | 364.553 | 7.56 | 1.63636 / 35.4 | element 7 |
| 14 | -74.877 | d14 | air |  |
| 15 | -658.084 | 2.78 | 1.60311 / 60.7 | element 8 |
| 16 | 98.754 | 1.04 | air |  |
| 17 | 113.422 | 8.33 | 1.57099 / 50.8 | element 9 |
| 18 | -4278.609 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of example 6 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | table of example 6 in text.md |
| f_3 | focal length | position 3 | 189 | mm | 0.756 | printed | table of example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the first and the third group (-133.33 and -549.96 mm) follow from
  the table to about four digits. The focal length at the long end is 0.1 percent shorter than
  printed, as in the other examples.
- Stop: the text prefers a place inside or next to the second unit, which begins with surface 7. It
  gives no distance.
- The patent does not print the distance of the image. The last thickness is calculated: 106.404,
  106.408, 106.412 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
