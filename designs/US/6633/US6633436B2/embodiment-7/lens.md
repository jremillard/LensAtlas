# Zoom projection lens, 12 elements, 25.82 to 33.56 mm, f/1.7 to 2

- lens: US6633436B2/embodiment-7
- source: US6633436B2
- example: Embodiment 7, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.82 to 33.56
- f_number: 1.7 to 2
- half_field_deg: 25.9 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 25.82 to 33.56 mm at f/1.7 to 2, with a half field of
25.9 to 20.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.82 | 1.7 | 25.9 | 7.78 | 11.21 | 5.18 | 9.5 | 0.37 | 2.454722 |
| 2 | 29.56 | not given | not given | 3.75 | 8.26 | 6.59 | 9.67 | 5.76 | 2.460622 |
| 3 | 33.56 | 2 | 20.4 | 0.71 | 5.02 | 8.3 | 9.08 | 10.92 | 2.461634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.911 | 5.07 | 1.62299 / 58.2 | element 1 |
| 2 | -270.889 | 0.15 | air |  |
| 3 | 51.492 | 1.71 | 1.60311 / 60.6 | element 2 |
| 4 | 22.39 | 8.02 | air |  |
| 5 | -54.854 | 1.32 | 1.60311 / 60.6 | element 3 |
| 6 | 43.535 | 6.69 | air |  |
| 7 | 67.853 | 1.95 | 1.834 / 37.2 | element 4 |
| 8 | 151.344 | d8 | air |  |
| 9 | 876.002 | 2.36 | 1.834 / 37.2 | element 5 |
| 10 | -66.859 | 1.91 | air |  |
| 11 | -31.164 | 1.01 | 1.72825 / 28.5 | element 6 |
| 12 | -41.1 | d12 | air |  |
| 13 | 34.251 | 3.86 | 1.72 / 50.2 | element 7 |
| 14 | -138.888 | 1.65 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 66.903 | 0.86 | 1.51633 / 64.1 | element 8 |
| 17 | 21.836 | d17 | air |  |
| 18 | -17.206 | 1.17 | 1.78472 / 25.7 | element 9 |
| 19 | 94.032 | 7.11 | 1.51633 / 64.1 | element 10 |
| 20 | -21.71 | 0.15 | air |  |
| 21 | -2571.385 | 5.11 | 1.6968 / 55.5 | element 11 |
| 22 | -36.325 | d22 | air |  |
| 23 | 56.701 | 4.24 | 1.7859 / 44.2 | element 12 |
| 24 | -280.783 | 7.47 | air |  |
| 25 | infinity | 41.5 | 1.62299 / 58.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.82 | mm | 0.103 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 29.56 | mm | 0.118 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 33.56 | mm | 0.134 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first position prints its focal length once more, with more digits: 25.82127 mm.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  2.455, 2.461 and 2.462 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
