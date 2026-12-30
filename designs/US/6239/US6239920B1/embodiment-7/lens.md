# Zoom lens, 9 elements, 4.8 to 13 mm, f/4.9

- lens: US6239920B1/embodiment-7
- source: US6239920B1
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm at f/4.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 4.9 | 1.454 | 9.31 | 4.498 | 1.008 | 7.67609 |
| 2 | 8.9 | 4.9 | 6.885 | 3.879 | 2.608 | 2.898 | 7.621455 |
| 3 | 13 | 4.9 | 9.51 | 1.254 | 1.159 | 4.347 | 7.531602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.77 | 0.9663 | 1.81263 / 25.46 | element 1 |
| 2 | 18.467 | 1.837 | air |  |
| 3 | 45.315 | 3.279 | 1.62555 / 58.12 | element 2 |
| 4 | -55.459 | 0.2 | air |  |
| 5 | 16.936 | 2.847 | 1.77621 / 49.62 | element 3 |
| 6 | 47.878 | d6 | air |  |
| 7 | 30.068 | 0.682 | 1.8393 / 37.34 | element 4 |
| 8 | 4.87 | 2.345 | air |  |
| 9 | -11.364 | 0.733 | 1.71615 / 53.94 | element 5 |
| 10 | 8.444 | 2.486 | 1.85505 / 23.78 | element 6 |
| 11 | -32.46 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 34.147 | 2.1 | 1.71615 / 53.94 | element 7 |
| 14 | -33.992 | d14 | air |  |
| 15 | 11.089 | 1.107 | 1.85505 / 23.78 | element 8 |
| 16 | 4.889 | 3.634 | 1.62555 / 58.12 | element 9 |
| 17 | -12.453 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 | filter |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.079 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.083 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.23 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are printed with one decimal; the table gives values up to 1.6 % longer, as in
  the other embodiments.
- Misprint corrected: d17 in the middle position is printed as 2.608, the same as d14. It is taken
  as 2.898, because d14 and d17 add up to 5.506 in the other positions; the image then stays in
  place.
- US6222681B1 prints the radius of surface 2 as 18.647; the image stays in place better with the
  18.467 of this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
