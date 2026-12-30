# Zoom lens, 11 elements, 39 to 107 mm, f/4 to 8

- lens: US5493447A/embodiment-5
- source: US5493447A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4 to 8
- half_field_deg: 28.6 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4 to 8, with a half field of 28.6 to
11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4 | 28.6 | 2.8209 | 4.1692 | 13.4931 | 7.296275 |
| 2 | 70.4 | 6 | 16.6 | 12.3285 | 2.3803 | 5.7744 | 25.615072 |
| 3 | 107 | 8 | 11.2 | 18.1683 | 1.0066 | 1.3083 | 45.400249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.7679 | 1.3 | 1.80384 / 33.89 | element 1 |
| 2 | 25.5759 | 2.7 | 1.58913 / 61.09 | element 2 |
| 3 | 784.706 | 0.1 | air |  |
| 4 | 19.6084 | 2.3 | 1.62041 / 60.14 | element 3 |
| 5 | 31.7562 | d5 | air |  |
| 6 | infinity | 1.5 | air | stop |
| 7 | -19.1326 | 1 | 1.79668 / 45.37 | element 4 |
| 8 | 15.1569 | 2.5 | 1.79504 / 28.56 | element 5 |
| 9 | -79.0196 | d9 | air |  |
| 10 | 911.4988 | 2 | 1.62041 / 60.14 | element 6 |
| 11 | -23.8323 | 0.1 | air |  |
| 12 | 58.9542 | 3.3 | 1.5186 / 69.98 | element 7 |
| 13 | -11.7249 | 1 | 1.78472 / 25.8 | element 8 |
| 14 | -21.0244 | d14 | air |  |
| 15 | -26.7893 | 2.5 | 1.78472 / 25.8 | element 9 |
| 16 | -18.8191 | 1 | air |  |
| 17 | -28.4817 | 1.3 | 1.713 / 53.93 | element 10 |
| 18 | -164.5709 | 4.4 | air |  |
| 19 | -16.2067 | 1.2 | 1.713 / 53.93 | element 11 |
| 20 | -64.8034 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 70.4 | mm | 0.282 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | back focus | position 1 | 7.2966 | mm | 0.0292 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | back focus | position 2 | 25.6158 | mm | 0.102 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | back focus | position 3 | 45.5701 | mm | 0.182 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
