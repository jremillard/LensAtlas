# Zoom lens, 12 elements, 39.03 to 84 mm, f/4.5 to 5.6

- lens: US4822152A/embodiment-1
- source: US4822152A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.03 to 84
- f_number: 4.5 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 12 elements with spherical surfaces only. The focal length is 39.03 to 84 mm at
f/4.5 to 5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 39.03 | 4.5 | not given | 1.55 | 6.817 | 15.018 | 9.940326 |
| 2 | not given | not given | not given | 6.568 | 5.252 | 8.553 | 23.438563 |
| 3 | 84 | 5.6 | not given | 13.44 | 3.306 | 3.116 | 39.109975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 54.037 | 3.5 | 1.6968 / 55.52 | element 2 |
| 3 | 685.901 | 0.15 | air |  |
| 4 | 30.109 | 3.6 | 1.51741 / 49.21 | element 3 |
| 5 | -735.755 | d5 | air |  |
| 6 | -49.662 | 1.219 | 1.7725 / 49.66 | element 4 |
| 7 | 19.014 | 3.001 | 1.80518 / 25.43 | element 5 |
| 8 | 94.078 | 1.292 | air |  |
| 9 | -26.594 | 1.18 | 1.72916 / 54.68 | element 6 |
| 10 | -46.031 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 39.181 | 1.708 | 1.67607 / 48.71 | element 7 |
| 13 | -46.68 | 0.15 | air |  |
| 14 | 23.666 | 2.521 | 1.58144 / 40.75 | element 8 |
| 15 | -30.712 | 0.941 | air |  |
| 16 | -21.719 | 1.603 | 1.80518 / 25.43 | element 9 |
| 17 | 24.143 | 2.484 | air |  |
| 18 | 45.176 | 3.266 | 1.56732 / 42.83 | element 10 |
| 19 | -21.874 | d19 | air |  |
| 20 | -26.797 | 2.72 | 1.68893 / 31.08 | element 11 |
| 21 | -16.928 | 3 | air |  |
| 22 | -15.303 | 1.295 | 1.7725 / 49.66 | element 12 |
| 23 | -510.056 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.03 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 84 | mm | 0.336 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Middle position: the patent prints the distances but no focal length. Calculated: 57.19 mm.
