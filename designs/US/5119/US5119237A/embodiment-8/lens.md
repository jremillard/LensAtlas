# Zoom lens, 11 elements, 6.18 to 34.917 mm, f/2 to 3

- lens: US5119237A/embodiment-8
- source: US5119237A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 34.917
- f_number: 2 to 3
- half_field_deg: 25.1 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 6.18 to 34.917 mm at f/2 to 3, with a half field of
25.1 to 4.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2 | 25.1 | 1.1 | 18.366 | 8.356 | 1 | 1.504482 |
| 2 | 14.69 | not given | not given | 12.039 | 7.426 | 6.02 | 3.336 | 1.504351 |
| 3 | 34.917 | 3 | 4.7 | 18.466 | 1 | 1.5 | 7.855 | 1.505081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2146 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 21.6454 | 0.06 | air |  |
| 3 | 22.1743 | 3.5 | 1.72916 / 54.68 | element 2 |
| 4 | -796.466 | d4 | air |  |
| 5 | -1267.1743 | 0.8 | 1.834 / 37.16 | element 3 |
| 6 | 9.6413 | 1.91 | air |  |
| 7 | -13.937 | 0.7 | 1.6968 / 55.52 | element 4 |
| 8 | 11.6953 | 2.6 | 1.84666 / 23.78 | element 5 |
| 9 | -41.5358 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 19.711 | 2.7 | 1.70154 / 41.21 | element 6 |
| 12 | -32.0635 | 0.15 | air |  |
| 13 | 11.4825 | 2.5 | 1.62299 / 58.14 | element 7 |
| 14 | 128.6507 | 0.66 | air |  |
| 15 | -20.3963 | 0.8 | 1.84666 / 23.78 | element 8 |
| 16 | 7.242 | 4.4 | 1.70154 / 41.21 | element 9 |
| 17 | -16.8465 | d17 | air |  |
| 18 | 37.5428 | 1 | 1.757 / 47.87 | element 10 |
| 19 | 7.3588 | 0.83 | air |  |
| 20 | 21.8186 | 2.1 | 1.76182 / 26.52 | element 11 |
| 21 | -23.6693 | 4.5 | air |  |
| 22 | infinity | 3.5 | 1.54771 / 62.83 |  |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 14.69 | mm | 0.0588 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 34.917 | mm | 0.14 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.4346). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
