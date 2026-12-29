# Zoom lens, 6 elements, 38.8 to 58.8 mm, f/4 to 6

- lens: US4929069A/table-6
- source: US4929069A
- example: Table 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 58.8
- f_number: 4 to 6
- half_field_deg: 28.65 to 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 38.8 to 58.8 mm at f/4 to 6, with a half field of 28.65 to 20.45
degrees. The table gives 3 positions.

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
| 1 | 38.8002 | 4 | 28.65 | 14.0398 | 12.217496 |
| 2 | 45.0002 | not given | not given | 10.2296 | 20.127923 |
| 3 | 58.8 | 6 | 20.45 | 4.6335 | 37.734527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.868 | 2.8 | 1.67003 / 47.1 | element 1 |
| 2 | 48.371 | 1.3 | air |  |
| 3 | -34.269 | 1.7 | 1.72342 / 38 | element 2 |
| 4 | 15.684 | 0.5 | air |  |
| 5 | 33.614 | 5.45 | 1.62041 / 60.3 | element 3 |
| 6 | -115.527 | 2.7 | air |  |
| 7 | 35.897 | 3.4 | 1.6516 / 58.5 | element 4 |
| 8 | -22.975 | d8 | air |  |
| 9 | -29.506 | 2.9 | 1.75692 / 31.7 | element 5 |
| 10 | -16.357 | 2.95 | air |  |
| 11 | -13.182 | 1.5 | 1.834 / 37.2 | element 6 |
| 12 | -69.316 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8002 | mm | 0.155 | printed | lens table of Table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.2169 | mm | 0.0489 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 45.0002 | mm | 0.18 | printed | lens table of Table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.1273 | mm | 0.0805 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | lens table of Table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.7341 | mm | 0.151 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
