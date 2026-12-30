# Wide-angle zoom lens, 11 elements, 100 to 189 mm, f/4 to 4.5

- lens: US4647160A/example-7
- source: US4647160A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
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
and a fixed weak negative group. 11 elements, all surfaces spherical. All lengths are scaled to a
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

| position | focal length | F-number | half field (deg) | d6 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 68.2795 | 4.1667 | 103.5703 |
| 2 | 150 | not given | not given | 21.3655 | 31.0781 | 103.5822 |
| 3 | 189 | 4.5 | 17.65 | 2.0831 | 51.9614 | 103.5935 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.496 | 4.17 | 1.69680 / 55.5 | element 1 |
| 2 | 44.543 | 19.14 | air |  |
| 3 | -244.153 | 3.33 | 1.69680 / 55.5 | element 2 |
| 4 | 395.064 | 0.16 | air |  |
| 5 | 66.007 | 5.82 | 1.75520 / 27.5 | element 3 |
| 6 | 105.219 | d6 | air |  |
| 7 | 75.991 | 8.31 | 1.62299 / 58.2 | element 4 |
| 8 | -341.577 | 5.56 | air |  |
| 9 | 54.235 | 5.08 | 1.67003 / 47.3 | element 5 |
| 10 | 98.156 | 0.42 | air |  |
| 11 | 58.163 | 4.28 | 1.51742 / 52.4 | element 6 |
| 12 | 114.48 | 3.52 | air |  |
| 13 | -772.289 | 7.02 | 1.84666 / 23.9 | element 7 |
| 14 | 42.489 | 13.62 | air |  |
| 15 | 221.276 | 6.12 | 1.68893 / 31.1 | element 8 |
| 16 | -94.558 | d16 | air |  |
| 17 | 833.334 | 2.78 | 1.58913 / 61.0 | element 9 |
| 18 | 91.667 | 2.22 | air |  |
| 19 | 112.083 | 8.33 | 1.56883 / 56.3 | element 10 |
| 20 | -277.778 | 2.78 | 1.58267 / 46.4 | element 11 |
| 21 | 464.309 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of example 7 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | table of example 7 in text.md |
| f_3 | focal length | position 3 | 189 | mm | 0.756 | printed | table of example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the first and the third group (-133.33 and -525.25 mm) follow from
  the table to about four digits. The focal length at the long end is 0.1 percent shorter than
  printed, as in the other examples.
- Stop: the text prefers a place inside or next to the second unit, which begins with surface 7. It
  gives no distance.
- The patent does not print the distance of the image. The last thickness is calculated: 103.570,
  103.582, 103.594 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
