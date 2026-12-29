# Zoom lens, 6 elements, 36.001 to 68 mm, f/4.1 to 7.5

- lens: US4929069A/table-2
- source: US4929069A
- example: Table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 68
- f_number: 4.1 to 7.5
- half_field_deg: 30.5 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.001 to 68 mm at f/4.1 to 7.5, with a half field of 30.5 to
17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.0007 | 4.1 | 30.5 | 11.5569 | 9.591803 |
| 2 | 50.0002 | not given | not given | 6.3876 | 23.605083 |
| 3 | 68.0003 | 7.5 | 17.8 | 2.8688 | 41.623356 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.139 | 2.5 | 1.5186 / 69.9 | element 1 |
| 2 | 25.439 | 2.5 | air |  |
| 3 | -17.871 | 4.5 | 1.80384 / 33.9 | element 2 |
| 4 | 21.446 | 0.4 | air |  |
| 5 | 26.319 | 4 | 1.53172 / 49 | element 3 |
| 6 | -14.601 | 0.5 | air |  |
| 7 | 20.589 | 4.5 | 1.54814 / 45.9 | element 4 |
| 8 | -56.295 | d8 | air |  |
| 9 | -17.775 | 1.9 | 1.78472 / 25.8 | element 5 |
| 10 | -14.986 | 5.8 | air |  |
| 11 | -12.81 | 1.3 | 1.90265 / 35.7 | element 6 |
| 12 | -46.351 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0007 | mm | 0.144 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5907 | mm | 0.0384 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 50.0002 | mm | 0.2 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.6029 | mm | 0.0944 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 68.0003 | mm | 0.272 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.6193 | mm | 0.166 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
