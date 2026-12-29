# Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 5.73

- lens: US6285502B1/embodiment-5
- source: US6285502B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 78
- f_number: 4.1 to 5.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 13 elements and one aspheric surface. The focal length is 22.6 to 78 mm at f/4.1
to 5.73. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 4.1 | not given | 1.845 | 10.978 | 5.3 | 28.95637 |
| 2 | 50.5 | 5.31 | not given | 14.212 | 5.009 | 1.349 | 39.538171 |
| 3 | 78 | 5.73 | not given | 19.892 | 2 | 1 | 43.147052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.151 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 51.344 | 6.55 | 1.58913 / 61.11 | element 2 |
| 3 | -227.303 | 0.1 | air |  |
| 4 | 26.595 | 4.25 | 1.713 / 53.93 | element 3 |
| 5 | 50.796 | d5 | air |  |
| 6 | 42.937 | 1.1 | 1.8042 / 46.5 | element 4 |
| 7 | 10.592 | 4.4 | air |  |
| 8 | -30.198 | 0.95 | 1.7545 / 51.57 | element 5 |
| 9 | 23.104 | 0.3 | air |  |
| 10 | 18.296 | 3.7 | 1.75 / 25.14 | element 6 |
| 11 | -41.997 | 0.94 | air |  |
| 12 | -15.369 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -55.424 | d13 | air | stop |
| 14 | infinity | 0.5 | air |  |
| 15 | 24.823 | 3.31 | 1.62041 / 60.29 | element 8 |
| 16 | -28.498 | 0.11 | air |  |
| 17 | 25.329 | 4.71 | 1.51742 / 52.15 | element 9 |
| 18 | -12.652 | 1.36 | 1.80741 / 31.59 | element 10 |
| 19 | 134.71 | d19 | air |  |
| 20 | 40.082 | 4.82 | 1.51823 / 58.96 | element 11 |
| 21 | -17.987 | 1.47 | air |  |
| 22 | -140.644 | 0.1 | 1.5179 / 52.31 | element 12, asphere |
| 23 | -57.516 | 1.4 | 1.805 / 40.97 | element 13 |
| 24 | 40.734 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.047E-04 | -3.4309E-07 | -5.3396E-10 | -1.4576E-11 | -6.9539E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
