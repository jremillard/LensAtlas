# Zoom lens, 9 elements, 35.998 to 78.024 mm, f/3.6 to 7.8

- lens: US4998808A/example-7
- source: US4998808A
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9978 to 78.0238
- f_number: 3.6 to 7.8
- half_field_deg: 30.35 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 35.9978 to 78.0238 mm at f/3.6 to 7.8, with a half
field of 30.35 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.293 behind surface 9, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 35.9978 | 3.6 | 30.35 | 10.1505 | 9.390078 |
| 2 | 55.0092 | not given | not given | 4.5747 | 27.159763 |
| 3 | 78.0238 | 7.8 | 15.55 | 1.4605 | 48.669105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.72 | 3.3 | 1.53172 / 49 | element 1 |
| 2 | 31.974 | 2.05 | air |  |
| 3 | -25.324 | 1.7 | 1.79668 / 45.4 | element 2 |
| 4 | 13.392 | 0.37 | air |  |
| 5 | 16.525 | 5.5 | 1.51823 / 59 | element 3 |
| 6 | -31.803 | 0.2 | air |  |
| 7 | 27.072 | 4.6 | 1.53172 / 49 | element 4 |
| 8 | -10.87 | 1.7 | 1.80458 / 25.5 | element 5 |
| 9 | -15.406 | 2.5868 | air |  |
| 10 | 135.651 | 1.3 | 1.5186 / 69.9 | element 6 |
| 11 | -135.651 | d11 | air |  |
| 12 | -34.578 | 2.8 | 1.80458 / 25.5 | element 7 |
| 13 | -15.527 | 1.8 | air |  |
| 14 | -14.559 | 1 | 1.80458 / 25.5 | element 8 |
| 15 | -39.036 | 2.6 | air |  |
| 16 | -13.855 | 1.2 | 1.6968 / 55.6 | element 9 |
| 17 | -66.874 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9978 | mm | 0.144 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3901 | mm | 0.0376 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 55.0092 | mm | 0.22 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.1616 | mm | 0.109 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 78.0238 | mm | 0.312 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.6752 | mm | 0.195 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the front and the rear part of the first lens group, in the space
  behind surface 9. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
