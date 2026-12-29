# Zoom lens, 12 elements, 22.6 to 78 mm, f/4.1 to 5.67

- lens: US5815321A/embodiment-7
- source: US5815321A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 78
- f_number: 4.1 to 5.67
- half_field_deg: 37.5 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 22.6 to 78 mm at f/4.1 to 5.67, with a half field of 37.5 to
12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 4.1 | 37.5 | 1.845 | 9.776 | 5.3 | 31.742718 |
| 2 | 50.5 | 5.26 | not given | 14.063 | 3.945 | 1.56 | 51.412511 |
| 3 | 78 | 5.67 | 12.5 | 23.329 | 2 | 1 | 58.999688 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.57 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 51.213 | 6.55 | 1.58913 / 61.11 | element 2 |
| 3 | -231.256 | 0.1 | air |  |
| 4 | 29.771 | 4.25 | 1.713 / 53.93 | element 3 |
| 5 | 41.486 | d5 | air |  |
| 6 | 48.547 | 1.1 | 1.8042 / 46.5 | element 4 |
| 7 | 10.166 | 4.4 | air |  |
| 8 | -29.871 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 20.567 | 0.3 | air |  |
| 10 | 17.091 | 3.7 | 1.75 / 25.14 | element 6 |
| 11 | -35.212 | 0.95 | air |  |
| 12 | -15.461 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -45.12 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 24.012 | 3.3 | 1.62041 / 60.29 | element 8 |
| 16 | -27.706 | 0.1 | air |  |
| 17 | 25.738 | 4.72 | 1.51742 / 52.15 | element 9 |
| 18 | -12.417 | 1.36 | 1.80741 / 31.59 | element 10 |
| 19 | 103.642 | d19 | air |  |
| 20 | 40.082 | 4.8 | 1.51823 / 58.96 | element 11 |
| 21 | -17.548 | 1.47 | air |  |
| 22 | -98.721 | 1.45 | 1.805 / 40.97 | element 12, asphere |
| 23 | 40.242 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -7.0354E-05 | -2.3711E-07 | -2.7543E-10 | -1.3964E-11 | 2.1543E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
