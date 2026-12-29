# Zoom lens, 9 elements, 36 to 102 mm, f/3.5 to 10.1

- lens: US5229887A/embodiment-7
- source: US5229887A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.5 to 10.1
- half_field_deg: 30.05 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 102 mm at f/3.5 to 10.1, with a half field of
30.05 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 30.05 | 17.874 | 1.012902 |
| 2 | 55 | not given | not given | 9.099 | 19.09355 |
| 3 | 102 | 10.1 | 12 | 1.437 | 63.82675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.343 | 2.4 | 1.62374 / 47.1 | element 1 |
| 2 | 37.529 | 3.1 | air |  |
| 3 | -25.763 | 5.35 | 1.80411 / 46.4 | element 2 |
| 4 | -3027.536 | 0.2 | air |  |
| 5 | 23.686 | 2.55 | 1.79631 / 40.9 | element 3 |
| 6 | 12.077 | 9 | 1.53996 / 59.7 | element 4 |
| 7 | -33.98 | 0.2 | air |  |
| 8 | 42.389 | 1.9 | 1.5168 / 64.1 | element 5 |
| 9 | 9484.102 | 1.05 | air |  |
| 10 | infinity | 1.25 | air | stop |
| 11 | 228.224 | 1.25 | 1.50137 / 56.5 | element 6 |
| 12 | -48.239 | d12 | air |  |
| 13 | -33.349 | 2.5 | 1.80411 / 46.4 | element 7 |
| 14 | -20.377 | 2.7 | air |  |
| 15 | -22.978 | 1.2 | 1.78797 / 47.5 | element 8 |
| 16 | -180.375 | 6.5 | air |  |
| 17 | -14.675 | 1.2 | 1.62041 / 60.3 | element 9 |
| 18 | -28.229 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.012 | mm | 0.00405 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.092 | mm | 0.0764 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.818 | mm | 0.255 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
