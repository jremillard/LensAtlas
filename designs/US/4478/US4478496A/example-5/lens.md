# Zoom lens, 9 elements, 103 to 195.3 mm, f/4.5

- lens: US4478496A/example-5
- source: US4478496A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 195.3
- f_number: 4.5
- half_field_deg: 12 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 103 to 195.3 mm at f/4.5, with a half field of 12 to 6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 12 | 1.47 | 14.87 | 128.072604 |
| 2 | 153.3 | 4.5 | not given | 32.53 | 7.81 | 128.089352 |
| 3 | 195.3 | 4.5 | 6 | 46.23 | 2.26 | 126.873456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.91 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 54.23 | 1.3 | air |  |
| 3 | 56.62 | 7.5 | 1.60738 / 56.8 | element 2 |
| 4 | -305.76 | d4 | air |  |
| 5 | -1042.38 | 1.6 | 1.54771 / 62.9 | element 3 |
| 6 | 56.52 | 3.63 | air |  |
| 7 | -52.77 | 1.6 | 1.67 / 57.4 | element 4 |
| 8 | 36.2 | 3.7 | 1.84666 / 23.9 | element 5 |
| 9 | 105.44 | d9 | air |  |
| 10 | 130.73 | 5 | 1.713 / 53.8 | element 6 |
| 11 | -59.07 | 0.77 | air |  |
| 12 | -85.88 | 1.9 | 1.7552 / 27.5 | element 7 |
| 13 | -137.92 | 0.15 | air |  |
| 14 | 56.1 | 6.7 | 1.58267 / 46.4 | element 8 |
| 15 | -45.28 | 1.8 | 1.84666 / 23.9 | element 9 |
| 16 | -329.48 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 153.3 | mm | 0.613 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 195.3 | mm | 0.781 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 193.037). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 10 is printed as 170.73 and taken as 130.73. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
