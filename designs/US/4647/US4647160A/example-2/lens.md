# Wide-angle zoom lens, 8 elements, 100 to 189 mm, f/4 to 4.5

- lens: US4647160A/example-2
- source: US4647160A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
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
and a fixed weak negative group. 8 elements, all surfaces spherical. All lengths are scaled to a
shortest focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.78 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 65.6161 | 4.1469 | 109.8871 |
| 2 | 150 | not given | not given | 20.5836 | 32.9514 | 109.8943 |
| 3 | 189 | 4.5 | 17.65 | 2.0744 | 55.3056 | 109.8963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.65 | 4.31 | 1.69680 / 55.5 | element 1 |
| 2 | 45.31 | 21.19 | air |  |
| 3 | -315.25 | 3.75 | 1.69680 / 55.5 | element 2 |
| 4 | 262.54 | 0.71 | air |  |
| 5 | 66.92 | 7.1 | 1.75520 / 27.5 | element 3 |
| 6 | 103.67 | d6 | air |  |
| 7 | 83.95 | 8.49 | 1.69680 / 55.5 | element 4 |
| 8 | -326.95 | 5.56 | air |  |
| 9 | 46.73 | 10.61 | 1.60729 / 49.2 | element 5 |
| 10 | 144.02 | 2.57 | air |  |
| 11 | -493.88 | 8.93 | 1.84666 / 23.9 | element 6 |
| 12 | 43.65 | 11.16 | air |  |
| 13 | 195.02 | 8.1 | 1.68893 / 31.1 | element 7 |
| 14 | -95.78 | d14 | air |  |
| 15 | 121.54 | 4.17 | 1.48749 / 70.1 | element 8 |
| 16 | 88.2 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of example 2 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | table of example 2 in text.md |
| f_3 | focal length | position 3 | 189 | mm | 0.756 | printed | table of example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the first and the third group (-133.33 and -687.9 mm) follow from the
  table to about four digits. The focal length at the long end is 0.1 percent shorter than printed,
  as in the other examples.
- Stop: the text puts it in the space between the first and the second lens of the second unit, which
  begins with surface 7. It gives no distance.
- The patent does not print the distance of the image. The last thickness is calculated: 109.887,
  109.894, 109.896 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
