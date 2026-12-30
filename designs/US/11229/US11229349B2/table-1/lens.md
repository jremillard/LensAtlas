# Zoom lens, 9 elements, 41.201 to 77.639 mm, f/11.45 to 21.57

- lens: US11229349B2/table-1
- source: US11229349B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.201 to 77.639
- f_number: 11.45 to 21.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Variable-magnification optical system and imaging
apparatus". It has 9 elements with spherical surfaces only. The focal length is 41.201 to 77.639 mm
at f/11.45 to 21.57. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 41.201 | 11.445 | not given | 2.402 | 25.167 | 19.683 |
| 2 | 56.987 | 15.83 | not given | 8.706 | 27.134 | 11.413 |
| 3 | 77.639 | 21.566 | not given | 12.209 | 32.435 | 2.608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.852 | air | stop |
| 2 | infinity | 0.9 | 1.5233 / 54.52 |  |
| 3 | infinity | 0.2 | air |  |
| 4 | 23.438 | 2.574 | 1.497 / 81.61 | element 1 |
| 5 | -34.98 | d5 | air |  |
| 6 | -15.067 | 0.7 | 2.0006 / 25.46 | element 2 |
| 7 | 31.443 | 1.338 | air |  |
| 8 | -17.999 | 1 | 1.834 / 37.35 | element 3 |
| 9 | -38.288 | 0.2 | air |  |
| 10 | 139.047 | 3.726 | 1.8467 / 23.78 | element 4 |
| 11 | -16.084 | d11 | air |  |
| 12 | 147.451 | 6.393 | 1.497 / 81.61 | element 5 |
| 13 | -31.032 | 0.2 | air |  |
| 14 | 43.037 | 8.056 | 1.497 / 81.61 | element 6 |
| 15 | -29.313 | 1.5 | 1.8467 / 23.78 | element 7 |
| 16 | -64.148 | d16 | air |  |
| 17 | -33.34 | 3.116 | 1.8467 / 23.78 | element 8 |
| 18 | -19.864 | 1.5 | 1.7725 / 49.62 | element 9 |
| 19 | 127.889 | 11.373 | air |  |
| 20 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.201 | mm | 0.165 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.139 | mm | 0.0606 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 56.987 | mm | 0.228 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 77.639 | mm | 0.311 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 14.9496). The
  patent means something else, or the number was misread.
