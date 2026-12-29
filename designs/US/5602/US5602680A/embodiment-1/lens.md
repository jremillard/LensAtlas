# Zoom projection lens, 10 elements, 90 to 34.9 mm, f/11 to 4.2

- lens: US5602680A/embodiment-1
- source: US5602680A
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 90 to 34.9
- f_number: 11 to 4.2
- half_field_deg: not given
- magnification: -0.1111 to -0.037
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 90 to 34.9 mm at f/11
to 4.2. It is used at a magnification of -0.1111 to -0.037. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 955.8229 | -0.1111 | 1 | 36.06 | -0.1010158 |
| 2 | 57.5 | 7 | not given | 989.2352 | -0.0625 | 11.9 | 15.85 | -0.1419395 |
| 3 | 34.9 | 4.2 | not given | 958.5112 | -0.03704 | 31.44 | 3.81 | -0.02472629 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.41 | 1.2 | 1.6968 / 56.5 | element 1 |
| 2 | 160.65 | 1.06 | 1.8052 / 25.4 | element 2 |
| 3 | -633.51 | 0.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 62.08 | 3.92 | 1.5014 / 56.3 | element 3 |
| 6 | -87.76 | 0.3 | air |  |
| 7 | 17.82 | 7.8 | 1.4952 / 79.7 | element 4 |
| 8 | -209.23 | 0.2 | air |  |
| 9 | 16.94 | 6.5 | 1.4983 / 65.1 | element 5 |
| 10 | -39.67 | 1.52 | 1.9135 / 32.5 | element 6 |
| 11 | 14.36 | 2.68 | air |  |
| 12 | 31.58 | 6 | 1.6734 / 29.3 | element 7 |
| 13 | -11.98 | 1.58 | 1.9326 / 27.9 | element 8 |
| 14 | -40.45 | 6.25 | air |  |
| 15 | -14.99 | 1.99 | 1.7725 / 49.8 | element 9 |
| 16 | 95.48 | 2.38 | air |  |
| 17 | 74.12 | 5.68 | 1.6734 / 28.9 | element 10 |
| 18 | -44.02 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 57.5 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 1/9, 1/16 and 1/27 of the three positions but no object
  distance. The table starts at the screen, so the object of the table is the screen and the image
  is the microfilm. The object distance and the last thickness are calculated from the
  magnification.
