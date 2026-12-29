# Zoom projection lens, 11 elements, 90 to 34.8 mm, f/11 to 4.2

- lens: US5602680A/embodiment-4
- source: US5602680A
- example: Embodiment 4, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 90 to 34.8
- f_number: 11 to 4.2
- half_field_deg: not given
- magnification: -0.1111 to -0.037
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Minolta Co., Ltd. from the patent "Finite conjugate distance zoom lens
system". It has 11 elements with spherical surfaces only. The focal length is 90 to 34.8 mm at f/11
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 11 | not given | 954.8564 | -0.1111 | 1 | 33.94 | -0.01317093 |
| 2 | 57.5 | 7 | not given | 987.7635 | -0.0625 | 12.02 | 13.59 | -0.09568049 |
| 3 | 34.8 | 4.2 | not given | 956.797 | -0.03704 | 31.77 | 1.46 | 0.01317038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.99 | 1.2 | 1.6968 / 56.5 | element 1 |
| 2 | 94.57 | 1.6 | 1.8052 / 25.4 | element 2 |
| 3 | 1266.37 | 0.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 76.63 | 4.5 | 1.5014 / 56.3 | element 3 |
| 6 | -110.81 | 0.3 | air |  |
| 7 | 44.63 | 2.8 | 1.4866 / 84.5 | element 4 |
| 8 | 150.37 | 0.09 | air |  |
| 9 | 20.16 | 7.5 | 1.4866 / 84.5 | element 5 |
| 10 | -231.43 | 0.22 | air |  |
| 11 | 19.08 | 6.3 | 1.4565 / 90.8 | element 6 |
| 12 | -65.23 | 3.32 | 1.9225 / 36 | element 7 |
| 13 | 14.16 | 2.73 | air |  |
| 14 | 33.03 | 7.42 | 1.6734 / 29.3 | element 8 |
| 15 | -12.91 | 2 | 1.9326 / 27.9 | element 9 |
| 16 | -60.47 | 6.5 | air |  |
| 17 | -17.11 | 2 | 1.7545 / 51.6 | element 10 |
| 18 | 223.26 | 1.65 | air |  |
| 19 | 80.08 | 6 | 1.6734 / 29.3 | element 11 |
| 20 | -43.21 | d20 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 90 | mm | 0.36 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 57.5 | mm | 0.23 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | lens table of Embodiment 4 in text.md |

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
