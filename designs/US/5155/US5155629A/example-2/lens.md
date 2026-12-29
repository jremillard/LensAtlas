# Zoom lens, 7 elements, 8.15 to 23.5 mm, f/2.8 to 5.7

- lens: US5155629A/example-2
- source: US5155629A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.15 to 23.5
- f_number: 2.8 to 5.7
- half_field_deg: 27.2 to 9.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 8.15 to 23.5 mm at f/2.8 to 5.7, with a half field of
27.2 to 9.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 8.15 | 2.8 | 27.2 | 13.92 | 7.73 | -0.039221 |
| 2 | 14 | 3.8 | 16 | 6.62 | 12.48 | -0.068798 |
| 3 | 23.5 | 5.7 | 9.6 | 2.5 | 20.2 | -0.126658 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.118 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 5.874 | 1.73 | air |  |
| 3 | -80.165 | 0.8 | 1.834 / 37.2 | element 2 |
| 4 | 13.226 | 0.6 | air |  |
| 5 | 10.2 | 1.55 | 1.80518 / 25.4 | element 3 |
| 6 | 68.846 | d6 | air |  |
| 7 | 10.249 | 1.93 | 1.51633 / 64.1 | element 4 |
| 8 | -29.528 | 0.1 | air |  |
| 9 | 6.324 | 2.57 | 1.6968 / 55.5 | element 5 |
| 10 | -11.976 | 1.73 | 1.834 / 37.2 | element 6 |
| 11 | 4.259 | 0.47 | air |  |
| 12 | 8.855 | 1.46 | 1.6228 / 57.1 | element 7 |
| 13 | 236.875 | d13 | air |  |
| 14 | infinity | 5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 23.3997). The
  patent means something else, or the number was misread.
