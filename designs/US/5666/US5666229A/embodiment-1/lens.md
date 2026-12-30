# Zoom lens, 10 elements, 38.68 to 110.059 mm, f/3.8 to 8.2

- lens: US5666229A/embodiment-1
- source: US5666229A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.68 to 110.059
- f_number: 3.8 to 8.2
- half_field_deg: 30.35 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.68 to 110.059 mm at f/3.8 to 8.2, with
a half field of 30.35 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.6798 | 3.8 | 30.35 | 2.7116 | 5.3867 | 3.9091 | 12.9295 | 9.575516 |
| 2 | 63.0106 | 5.3 | 18.6 | 8.7329 | 3.5117 | 5.7841 | 6.9082 | 25.289839 |
| 3 | 110.059 | 8.2 | 10.9 | 13.8183 | 1.6367 | 7.6591 | 1.8229 | 54.102459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7433 | 1.625 | 1.80518 / 25.35 | element 1 |
| 2 | 25.6137 | 0.625 | air |  |
| 3 | 22.6914 | 3.5 | 1.5168 / 64.1 | element 2 |
| 4 | -308.3136 | d4 | air |  |
| 5 | -22.3683 | 1.25 | 1.77279 / 49.45 | element 3 |
| 6 | 25.0827 | 2.875 | 1.71736 / 29.46 | element 4 |
| 7 | -262.0983 | d7 | air |  |
| 8 | -118.9653 | 2 | 1.6935 / 53.72 | element 5 |
| 9 | -28.331 | d9 | air |  |
| 10 | infinity | 1.875 | air | stop |
| 11 | 29.9822 | 3.75 | 1.5186 / 69.98 | element 6 |
| 12 | -12.5528 | 1.5 | 1.80384 / 33.89 | element 7 |
| 13 | -21.7448 | d13 | air |  |
| 14 | -33.5961 | 2.75 | 1.7552 / 27.61 | element 8 |
| 15 | -21.3898 | 1.875 | air |  |
| 16 | -68.8834 | 1.5 | 1.7481 / 52.3 | element 9 |
| 17 | -369.8288 | 4.125 | air |  |
| 18 | -15.2111 | 1.5 | 1.713 / 53.93 | element 10 |
| 19 | -392.9018 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6798 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.0106 | mm | 0.252 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 110.059 | mm | 0.44 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5748 | mm | 0.0383 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.2882 | mm | 0.101 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.687 | mm | 0.223 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- bf_3: the patent prints 55.6870. Its condition (1), (Bft - Bfw)/(ft - fw) = 0.624, gives 54.11,
  the calculated value.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 54.1025). The
  patent means something else, or the number was misread.
