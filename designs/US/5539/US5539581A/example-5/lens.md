# Zoom lens, 7 elements, 36 to 77.6 mm, f/4.1 to 5.94

- lens: US5539581A/example-5
- source: US5539581A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 4.1 to 5.94
- half_field_deg: 32.15 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corp. from the patent "Zoom lens system". It has 7 elements with spherical
surfaces only. The focal length is 36 to 77.6 mm at f/4.1 to 5.94, with a half field of 32.15 to
15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.9 behind surface 8, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.15 | 25.7478 | 48.3308 |
| 2 | 50 | not given | not given | 12.7973 | 59.8423 |
| 3 | 77.6 | 5.94 | 15.55 | 0.9535 | 82.536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.75 | 1.6 | 1.79668 / 45.4 | element 1 |
| 2 | 18.57 | 6 | air |  |
| 3 | -198.59 | 1.5 | 1.79668 / 45.4 | element 2 |
| 4 | 49.752 | 1.8 | air |  |
| 5 | 32.337 | 3.5 | 1.79504 / 28.6 | element 3 |
| 6 | 264.002 | d6 | air |  |
| 7 | 25.468 | 3.1 | 1.62041 / 60.1 | element 4 |
| 8 | -95.801 | 1.8 | air |  |
| 9 | 18.85 | 3.5 | 1.58913 / 61 | element 5 |
| 10 | 317.323 | 0.7 | air |  |
| 11 | -76.224 | 3.7 | 1.80384 / 33.9 | element 6 |
| 12 | 15.61 | 5.9 | air |  |
| 13 | -436.925 | 2 | 1.62041 / 60.1 | element 7 |
| 14 | -29.606 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the lenses L4 and L5 of the second lens unit.
