# Zoom lens, 7 elements, 141.88 to 106.25 mm, f/8 to 6.9

- lens: US5418648A/embodiment-1
- source: US5418648A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.88 to 106.25
- f_number: 8 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Varifocal lens system". It has 7
elements with spherical surfaces only. The focal length is 141.88 to 106.25 mm at f/8 to 6.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 141.88 | 8 | not given | 1.474 | 139.360734 |
| 2 | 120.09 | 7.3 | not given | 18.195 | 128.495064 |
| 3 | 106.25 | 6.9 | not given | 33.904 | 120.849167 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.22 | 10 | 1.713 / 53.9 | element 1 |
| 2 | -58.52 | 4.31 | 1.58144 / 40.8 | element 2 |
| 3 | 62.443 | 17.5 | air |  |
| 4 | -42.706 | 2.5 | 1.56873 / 63.1 | element 3 |
| 5 | 55.226 | 11.5 | 1.60342 / 38 | element 4 |
| 6 | -89.976 | d6 | air |  |
| 7 | 54.148 | 4.8 | 1.713 / 53.9 | element 5 |
| 8 | -72.787 | 3.5 | air |  |
| 9 | -43.474 | 14.48 | 1.5927 / 35.4 | element 6 |
| 10 | 57 | 1.1 | air |  |
| 11 | 1276.271 | 5 | 1.48749 / 70.4 | element 7 |
| 12 | -41.233 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.88 | mm | 0.568 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 120.09 | mm | 0.48 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 106.25 | mm | 0.425 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 121.099). The
  patent means something else, or the number was misread.
