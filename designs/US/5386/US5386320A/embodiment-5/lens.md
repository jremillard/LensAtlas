# Zoom lens, 13 elements, 21.1 to 35 mm, f/2.8

- lens: US5386320A/embodiment-5
- source: US5386320A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.1 to 35
- f_number: 2.8
- half_field_deg: 46.9 to 32.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 21.1 to 35 mm at f/2.8, with a half field
of 46.9 to 32.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d26 |
|---|---|---|---|---|---|---|
| 1 | 21.1 | 2.8 | 46.9 | 1.5 | 20.865 | 36.989614 |
| 2 | 27.1 | 2.8 | 39.4 | 4.057 | 10.535 | 44.749402 |
| 3 | 35 | 2.8 | 32.25 | 1.5 | 4.541 | 53.302922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.8232 | 3.8 | 1.883 / 40.78 | element 1 |
| 2 | 265.0478 | 0.1 | air |  |
| 3 | 54.3252 | 1.7 | 1.7865 / 50 | element 2 |
| 4 | 22.1085 | 6.0262 | air |  |
| 5 | 61.9112 | 1.7 | 1.863 / 41.53 | element 3 |
| 6 | 35.2817 | 0.6585 | air |  |
| 7 | 42.8591 | 2.9168 | 1.56907 / 71.3 | element 4 |
| 8 | 143.3148 | d8 | air |  |
| 9 | 69.7418 | 1.7 | 1.6968 / 56.49 | element 5 |
| 10 | 19.3825 | 3.8734 | air |  |
| 11 | 266.1766 | 1.7 | 1.755 / 52.33 | element 6 |
| 12 | 46.0754 | 2.4958 | air |  |
| 13 | 29.5014 | 6.681 | 1.74 / 28.29 | element 7 |
| 14 | 116.9584 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 191.239 | 3.0844 | 1.6583 / 57.33 | element 8 |
| 17 | -52.9695 | 0.1 | air |  |
| 18 | 21.2825 | 8.4805 | 1.58313 / 59.36 | element 9 |
| 19 | -85.0492 | 1.4981 | air |  |
| 20 | -43.4697 | 7.5 | 1.874 / 35.26 | element 10 |
| 21 | 24.8478 | 1.9769 | air |  |
| 22 | 148.0842 | 3.4843 | 1.603 / 65.48 | element 11 |
| 23 | -28.2615 | 0.1 | air |  |
| 24 | 783.6786 | 4.6057 | 1.60311 / 60.7 | element 12 |
| 25 | -19.1652 | 1.2 | 1.834 / 37.16 | element 13 |
| 26 | -37.8748 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.1 | mm | 0.0844 | printed | lens table of Embodiment 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 46.9 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 27.1 | mm | 0.108 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
