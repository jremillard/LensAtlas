# Zoom lens, 16 elements, 28.9 to 129.62 mm, f/3.63 to 5.05

- lens: US6147810A/example-4
- source: US6147810A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 129.62
- f_number: 3.63 to 5.05
- half_field_deg: 36.8 to 9.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 16 elements with spherical surfaces
only. The focal length is 28.9 to 129.62 mm at f/3.63 to 5.05, with a half field of 36.8 to 9.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.63 | 36.8 | 0.5 | 1.28 | 16.62 | 1.97 | 7.74 | 37.9349 |
| 2 | 58.86 | not given | not given | 14.24 | 2.46 | 9.04 | 7.12 | 2.59 | 45.32759 |
| 3 | 129.62 | 5.05 | 9.45 | 28.14 | 6.6 | 1.77 | 9.48 | 0.23 | 48.53704 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.438 | 2 | 1.846659 / 23.8 | element 1 |
| 2 | 53.376 | 8.81 | 1.696797 / 55.5 | element 2 |
| 3 | 416.468 | 0.12 | air |  |
| 4 | 42.711 | 6.58 | 1.696797 / 55.5 | element 3 |
| 5 | 104.659 | d5 | air |  |
| 6 | 61.437 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 18.345 | 5.45 | air |  |
| 8 | -164.382 | 1.5 | 1.698947 / 30.1 | element 5 |
| 9 | -63.504 | d9 | air |  |
| 10 | -52.701 | 1.1 | 1.882997 / 40.8 | element 6 |
| 11 | 19.537 | 1.31 | air |  |
| 12 | 21.028 | 3.35 | 1.846658 / 23.9 | element 7 |
| 13 | -126.059 | 0.61 | air |  |
| 14 | -45.272 | 1.1 | 1.806098 / 41 | element 8 |
| 15 | 113.769 | d15 | air |  |
| 16 | infinity | 0 | air | stop |
| 17 | 25.691 | 1.2 | 1.846659 / 23.8 | element 9 |
| 18 | 13.45 | 4.76 | 1.603112 / 60.7 | element 10 |
| 19 | -70.911 | 0.12 | air |  |
| 20 | 26.195 | 1.77 | 1.772499 / 49.6 | element 11 |
| 21 | 63.034 | d21 | air |  |
| 22 | -52.944 | 3.08 | 1.755199 / 27.5 | element 12 |
| 23 | -12.463 | 1.1 | 1.804 / 46.6 | element 13 |
| 24 | 579.525 | d24 | air |  |
| 25 | 132.613 | 4.95 | 1.48749 / 70.2 | element 14 |
| 26 | -18.301 | 0.12 | air |  |
| 27 | 79.081 | 2.45 | 1.696797 / 55.5 | element 15 |
| 28 | -73.176 | 3.7 | air |  |
| 29 | -17.191 | 1.4 | 1.846659 / 23.8 | element 16 |
| 30 | -62.994 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 58.86 | mm | 0.235 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 129.62 | mm | 0.518 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 128.058). The
  patent prints spaces for this position that do not give them.
