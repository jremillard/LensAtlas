# Zoom lens, 9 elements, 36.044 to 78.007 mm, f/3.6 to 7.7

- lens: US4998808A/example-3
- source: US4998808A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0441 to 78.0071
- f_number: 3.6 to 7.7
- half_field_deg: 30.7 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.0441 to 78.0071 mm at f/3.6 to 7.7, with a half
field of 30.7 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.303 behind surface 9, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 36.0441 | 3.6 | 30.7 | 10.8398 | 9.378845 |
| 2 | 55.0948 | not given | not given | 4.8908 | 27.627916 |
| 3 | 78.0071 | 7.7 | 15.55 | 1.5848 | 49.57671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.433 | 2.9 | 1.53172 / 49.1 | element 1 |
| 2 | 64.652 | 1.8 | air |  |
| 3 | -28.785 | 2 | 1.79631 / 40.9 | element 2 |
| 4 | 18.781 | 2 | air |  |
| 5 | 32.171 | 4.5 | 1.60342 / 38.1 | element 3 |
| 6 | -54.513 | 0.6 | air |  |
| 7 | 39.143 | 4.6 | 1.56883 / 56 | element 4 |
| 8 | -10.223 | 1.7 | 1.79504 / 28.6 | element 5 |
| 9 | -16.962 | 2.6064 | air |  |
| 10 | 145.857 | 1.2 | 1.60311 / 60.7 | element 6 |
| 11 | -145.856 | d11 | air |  |
| 12 | -37.346 | 2.7 | 1.79504 / 28.6 | element 7 |
| 13 | -16.086 | 1.7 | air |  |
| 14 | -15.768 | 1.2 | 1.80384 / 33.9 | element 8 |
| 15 | -37.517 | 2.3 | air |  |
| 16 | -14.368 | 1.3 | 1.79668 / 45.4 | element 9 |
| 17 | -63.175 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0441 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3796 | mm | 0.0375 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 55.0948 | mm | 0.22 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.6287 | mm | 0.111 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 78.0071 | mm | 0.312 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.577 | mm | 0.198 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the front and the rear part of the first lens group, in the space
  behind surface 9. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
