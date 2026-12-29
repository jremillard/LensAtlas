# Zoom lens, 6 elements, 7.2 to 14.311 mm, f/3.51 to 4.92

- lens: US6349002B1/embodiment-5
- source: US6349002B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 14.311
- f_number: 3.51 to 4.92
- half_field_deg: 30.46 to 15.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system and imaging
apparatus equipped with thereof". It has 6 elements with spherical surfaces only. The focal length
is 7.2 to 14.311 mm at f/3.51 to 4.92, with a half field of 30.46 to 15.86 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.51 | 30.465 | 15.76 | 1 | 3.968573 |
| 2 | 10.747 | 4.33 | 20.84 | 9.72917 | 7.03083 | 3.292624 |
| 3 | 14.311 | 4.92 | 15.86 | 5.54094 | 11.21906 | 3.56546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.7058 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | -118.7295 | 1 | 1.713 / 53.9 | element 2 |
| 3 | 9.5064 | d3 | air |  |
| 4 | infinity | 0.8 | air | stop |
| 5 | 6.3386 | 2.5 | 1.7481 / 52.3 | element 3 |
| 6 | -26.3063 | 2.2 | air |  |
| 7 | -5.1115 | 0.9 | 1.80518 / 25.4 | element 4 |
| 8 | 9.3344 | 0.6 | air |  |
| 9 | infinity | 2.5 | 1.79631 / 40.9 | element 5 |
| 10 | -7.0714 | d10 | air |  |
| 11 | 13.9396 | 2.8 | 1.58913 / 61.1 | element 6 |
| 12 | -32.8863 | 0.5 | air |  |
| 13 | infinity | 3.34 | 1.5168 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.969 | mm | 0.0159 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.747 | mm | 0.043 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.293 | mm | 0.0132 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.311 | mm | 0.0572 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.566 | mm | 0.0143 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
