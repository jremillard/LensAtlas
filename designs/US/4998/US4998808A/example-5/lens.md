# Zoom lens, 9 elements, 36.046 to 78.012 mm, f/3.6 to 7.8

- lens: US4998808A/example-5
- source: US4998808A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0456 to 78.0124
- f_number: 3.6 to 7.8
- half_field_deg: 30.75 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.0456 to 78.0124 mm at f/3.6 to 7.8, with a half
field of 30.75 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.266 behind surface 9, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 36.0456 | 3.6 | 30.75 | 10.5805 | 9.296166 |
| 2 | 55.0977 | not given | not given | 4.6315 | 27.548237 |
| 3 | 78.0124 | 7.8 | 15.6 | 1.3255 | 49.501691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.855 | 3.3 | 1.54814 / 45.9 | element 1 |
| 2 | 55.214 | 1.8 | air |  |
| 3 | -32.377 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 14.43 | 2 | air |  |
| 5 | 23.497 | 4 | 1.51835 / 60.3 | element 3 |
| 6 | -49.678 | 0.6 | air |  |
| 7 | 37.615 | 4.6 | 1.53172 / 49 | element 4 |
| 8 | -9.497 | 1.7 | 1.80458 / 25.5 | element 5 |
| 9 | -14.401 | 2.5319 | air |  |
| 10 | 125.33 | 1.3 | 1.51835 / 60.3 | element 6 |
| 11 | -125.33 | d11 | air |  |
| 12 | -35.552 | 2.8 | 1.80458 / 25.5 | element 7 |
| 13 | -15.907 | 1.8 | air |  |
| 14 | -14.971 | 1 | 1.80458 / 25.5 | element 8 |
| 15 | -38.073 | 2.6 | air |  |
| 16 | -14.368 | 1.2 | 1.6968 / 55.6 | element 9 |
| 17 | -76.229 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0456 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.2949 | mm | 0.0372 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 55.0977 | mm | 0.22 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.5452 | mm | 0.11 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 78.0124 | mm | 0.312 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.4954 | mm | 0.198 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the front and the rear part of the first lens group, in the space
  behind surface 9. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
