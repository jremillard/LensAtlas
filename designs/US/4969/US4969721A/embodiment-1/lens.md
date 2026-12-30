# Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4969721A/embodiment-1
- source: US4969721A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2.8
- half_field_deg: 24.35 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 9.27 to 26.19 mm at f/2.8, with a half field of 24.35
to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 24.35 | 0.6 | 0.8 | 13.449 | 0.279987 |
| 2 | 15.58 | 2.8 | not given | 7.282 | 1.466 | 6.102 | 0.279524 |
| 3 | 26.19 | 2.8 | 9.1 | 12.749 | 0.8 | 1.3 | 0.279987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.5698 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.2436 | 0.38 | air |  |
| 3 | 16.2889 | 5.5 | 1.6968 / 55.52 | element 2 |
| 4 | 1264.213 | d4 | air |  |
| 5 | 52.6236 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 8.9934 | 2.3 | air |  |
| 7 | -17.5175 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 13 | 1.6 | 1.69895 / 30.12 | element 5 |
| 9 | 25.3099 | d9 | air |  |
| 10 | 22.5861 | 1.9 | 1.84666 / 23.78 | element 6 |
| 11 | -89.7285 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 10.0989 | 5.8658 | 1.72342 / 38.03 | element 7 |
| 14 | -38.4266 | 0.5 | air |  |
| 15 | -12.5379 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | 12.3959 | 1.8688 | air |  |
| 17 | 53.9661 | 3.2 | 1.6968 / 55.52 | element 9 |
| 18 | -12.8206 | 0.15 | air |  |
| 19 | 25.9278 | 2.3 | 1.6968 / 55.52 | element 10 |
| 20 | -41.7135 | 4 | air |  |
| 21 | infinity | 10.1 | 1.51633 / 64.15 |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.0623 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.4655). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 7 is printed as -71.5175 and taken as -17.5175. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
