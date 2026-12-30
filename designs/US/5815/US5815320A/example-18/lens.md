# Zoom lens, 10 elements, 39.04 to 111.52 mm, f/4 to 8

- lens: US5815320A/example-18
- source: US5815320A
- example: Example 18, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.04 to 111.52
- f_number: 4 to 8
- half_field_deg: 29.45 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 39.04 to 111.52 mm at f/4 to 8, with a half field of 29.45 to 11
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.04 | 4 | 29.45 | 2.9 | 3.76 | 13.82 | 6.223494 |
| 2 | not given | not given | not given | 11.91 | 2.49 | 6.6 | 24.533951 |
| 3 | 111.52 | 8 | 11 | 22.74 | 1.51 | 1.04 | 48.531281 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.243 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 22.421 | 2.8 | 1.48749 / 70.2 | element 2 |
| 3 | 263.666 | d3 | air |  |
| 4 | infinity | 2.15 | air | stop |
| 5 | -15.714 | 0.8 | 1.7432 / 49.3 | element 3 |
| 6 | 17.564 | 2.2 | 1.48749 / 70.2 | element 4 |
| 7 | -38.955 | 1.26 | air |  |
| 8 | 93.447 | 2.36 | 1.84666 / 23.8 | element 5 |
| 9 | -25.249 | d9 | air |  |
| 10 | 188.681 | 1.1 | 1.84666 / 23.8 | element 6 |
| 11 | 14.87 | 4.5 | 1.713 / 53.8 | element 7 |
| 12 | -24.971 | d12 | air |  |
| 13 | -32.62 | 2.8 | 1.84666 / 23.8 | element 8 |
| 14 | -19.223 | 0.15 | air |  |
| 15 | -26.534 | 1.4 | 1.6935 / 53.2 | element 9 |
| 16 | 226.619 | 5.56 | air |  |
| 17 | -16.011 | 1.7 | 1.7432 / 49.3 | element 10 |
| 18 | -41.299 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.04 | mm | 0.156 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 111.52 | mm | 0.446 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints 39.26, 64.17 and 106.32 as focal lengths over the variable spaces. They belong
  to another example: 39.04 to 111.52 in the heading fits.
