# Zoom lens, 8 elements, 36.044 to 78.006 mm, f/3.6 to 7.7

- lens: US4998808A/example-1
- source: US4998808A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0437 to 78.0057
- f_number: 3.6 to 7.7
- half_field_deg: 30.7 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36.0437 to 78.0057 mm at f/3.6 to 7.7, with a half
field of 30.7 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.316 behind surface 8, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 36.0437 | 3.6 | 30.7 | 10.818 | 9.383907 |
| 2 | 55.094 | not given | not given | 4.8699 | 27.635523 |
| 3 | 78.0057 | 7.7 | 15.6 | 1.5639 | 49.591961 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.276 | 2.55 | 1.51454 / 54.6 | element 1 |
| 2 | 41.199 | 2.4 | air |  |
| 3 | -18.216 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 20.273 | 1 | air |  |
| 5 | 26.298 | 5.9 | 1.51835 / 60.3 | element 3 |
| 6 | -14.175 | 0.15 | air |  |
| 7 | 25.498 | 3.2 | 1.49782 / 82.6 | element 4 |
| 8 | -76.411 | 2.6326 | air |  |
| 9 | 125.408 | 1.2 | 1.5186 / 70.1 | element 5 |
| 10 | -125.408 | d10 | air |  |
| 11 | -37.346 | 2.7 | 1.79504 / 28.6 | element 6 |
| 12 | -16.086 | 1.7 | air |  |
| 13 | -15.768 | 1.2 | 1.80384 / 33.9 | element 7 |
| 14 | -37.517 | 2.3 | air |  |
| 15 | -14.368 | 1.3 | 1.79668 / 45.4 | element 8 |
| 16 | -63.175 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0437 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3794 | mm | 0.0375 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 55.094 | mm | 0.22 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.6282 | mm | 0.111 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 78.0057 | mm | 0.312 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.576 | mm | 0.198 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the front and the rear part of the first lens group, in the space
  behind surface 8. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
