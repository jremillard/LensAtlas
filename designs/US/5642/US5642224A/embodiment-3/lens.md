# Zoom lens, 10 elements, 83.2 to 166 mm, f/4.62 to 5.84

- lens: US5642224A/embodiment-3
- source: US5642224A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 83.2 to 166
- f_number: 4.62 to 5.84
- half_field_deg: 14.46 to 7.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction
function". It has 10 elements with spherical surfaces only. The focal length is 83.2 to 166 mm at
f/4.62 to 5.84, with a half field of 14.46 to 7.14 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 83.2 | 4.62 | 14.46 | 1.96 | 25.24 | 0.336 | 20.313 | 40.144112 |
| 2 | 166 | 5.84 | 7.14 | 35.092 | 10.84 | 14.727 | 5.922 | 54.536421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.733 | 1.8 | 1.79504 | element 1 |
| 2 | 38.91 | 0.43 | air |  |
| 3 | 41.785 | 5.3 | 1.59319 | element 2 |
| 4 | -430.357 | d4 | air |  |
| 5 | -48.679 | 1.1 | 1.84042 | element 3 |
| 6 | 35.75 | 3 | 1.80518 | element 4 |
| 7 | -1346.158 | d7 | air |  |
| 8 | -166.474 | 1.1 | 1.84666 | element 5 |
| 9 | 73.573 | 5.5 | 1.60311 | element 6 |
| 10 | -32.325 | d10 | air |  |
| 11 | 32.688 | 5.8 | 1.53172 | element 7 |
| 12 | -34.756 | 1 | 1.834 | element 8 |
| 13 | -104.388 | d13 | air |  |
| 14 | -128.191 | 2.8 | 1.80518 | element 9 |
| 15 | -30.24 | 1.1 | air |  |
| 16 | -28.083 | 1.2 | 1.77279 | element 10 |
| 17 | 39.596 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83.2 | mm | 0.333 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.139 | mm | 0.161 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 166 | mm | 0.664 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.53 | mm | 0.218 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is between the second and the third lens unit, that is
  in front of surface 8. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
