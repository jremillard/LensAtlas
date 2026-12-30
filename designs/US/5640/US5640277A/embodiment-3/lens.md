# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US5640277A/embodiment-3
- source: US5640277A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture medium telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 85 mm at f/1.43.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.984 | 10.6 | 1.603 / 65.42 | element 1 |
| 2 | 404.122 | 0.2 | air |  |
| 3 | 41.018 | 7.9 | 1.80411 / 46.55 | element 2 |
| 4 | 70.927 | 4.8 | air |  |
| 5 | 105.324 | 2.4 | 1.71736 / 29.46 | element 3 |
| 6 | 27.947 | 18.298 | air |  |
| 7 | 48.41 | 5 | 1.80454 / 39.61 | element 4 |
| 8 | 238.0767 | 2.3 | air |  |
| 9 | -79.238 | 2.2 | 1.64831 / 33.75 | element 5 |
| 10 | 45.331 | 4 | air |  |
| 11 | infinity | 3.4 | air | stop |
| 12 | -53.764 | 2 | 1.6727 / 32.17 | element 6 |
| 13 | 63.939 | 9 | 1.86994 / 39.82 | element 7 |
| 14 | -58.112 | 0.2 | air |  |
| 15 | 96.39 | 3.6 | 1.78797 / 47.47 | element 8 |
| 16 | -174.7209 | 1.098 | air |  |
| 17 | -295.508 | 2 | 1.77279 / 49.45 | element 9 |
| 18 | -214.278 | 38.1155 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.12 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
