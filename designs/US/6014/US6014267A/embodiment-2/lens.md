# Zoom lens, 11 elements, 50 to 34 mm, f/3

- lens: US6014267A/embodiment-2
- source: US6014267A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50 to 34
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 11
elements and 2 aspheric surfaces. The focal length is 50 to 34 mm at f/3. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 50 | 3 | not given | 2 | 15.118 | -0.002874 |
| 2 | 42 | 3 | not given | 16.909 | 8.809 | -0.00183 |
| 3 | 34 | 3 | not given | 38.834 | 2.5 | -0.000995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.908 | 3.3 | 1.497 / 81.61 | element 1 |
| 2 | 24.944 | 7.3 | air |  |
| 3 | 41.729 | 4.8 | 1.493 / 58.34 | element 2, asphere |
| 4 | 38.766 | 23.6 | air |  |
| 5 | -25.291 | 7.3 | 1.62041 / 60.29 | element 3 |
| 6 | -27.691 | d6 | air |  |
| 7 | -256.692 | 3 | 1.80518 / 25.43 | element 4 |
| 8 | 72.634 | 8.8 | 1.6779 / 55.38 | element 5 |
| 9 | -72.634 | 0.25 | air |  |
| 10 | 54.148 | 6.2 | 1.6779 / 55.38 | element 6 |
| 11 | -1697.908 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -130.819 | 2.7 | 1.7545 / 51.57 | element 7 |
| 14 | 38.15 | 5.5 | 1.8335 / 21 | element 8 |
| 15 | 90.019 | 52 | air |  |
| 16 | 10234.368 | 3 | 1.84666 / 23.82 | element 9 |
| 17 | 66.033 | 2.8 | air |  |
| 18 | 81.606 | 7.5 | 1.493 / 58.34 | element 10 |
| 19 | -120.968 | 0.3 | air | asphere |
| 20 | 76.088 | 12 | 1.497 / 81.61 | element 11 |
| 21 | -56.82 | 48.042 | air |  |
| 22 | infinity | 35.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1 | 2.4785E-06 | 1.6525E-09 | 2.3102E-12 | 2.6012E-15 |
| 19 | 0 | 1.4686E-06 | 1.3387E-09 | -1.1972E-12 | 1.3612E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
