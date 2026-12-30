# Zoom lens, 7 elements, 141.93 to 106.36 mm, f/8 to 6.9

- lens: US5418648A/embodiment-2
- source: US5418648A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.93 to 106.36
- f_number: 8 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Varifocal lens system". It has 7
elements with spherical surfaces only. The focal length is 141.93 to 106.36 mm at f/8 to 6.9. The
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
| 1 | 141.93 | 8 | not given | 1.909 | 138.410899 |
| 2 | 121.06 | 7.3 | not given | 19.373 | 127.767005 |
| 3 | 106.36 | 6.9 | not given | 35.822 | 120.259665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.804 | 10 | 1.72 / 50.3 | element 1 |
| 2 | -58.965 | 4.31 | 1.60342 / 38 | element 2 |
| 3 | 62.024 | 16.32 | air |  |
| 4 | -43.535 | 2.5 | 1.56872 / 63.1 | element 3 |
| 5 | 51.472 | 11.6 | 1.60342 / 38 | element 4 |
| 6 | -88.822 | d6 | air |  |
| 7 | 54.205 | 4.8 | 1.713 / 53.9 | element 5 |
| 8 | -70.568 | 3.5 | air |  |
| 9 | -43.035 | 14.48 | 1.5927 / 35.4 | element 6 |
| 10 | 57.384 | 1.1 | air |  |
| 11 | 6989.799 | 5 | 1.48749 / 70.4 | element 7 |
| 12 | -41.752 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.93 | mm | 0.568 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 198.56 | mm | 0.794 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 121.06 | mm | 0.484 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 165.27 | mm | 0.661 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 106.36 | mm | 0.425 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 147.14 | mm | 0.589 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 138.411),
  `bf_2` (calculated 127.767), `bf_3` (calculated 120.26). The patent means something else, or the
  number was misread.
