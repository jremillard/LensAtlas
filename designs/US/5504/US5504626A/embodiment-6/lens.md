# Zoom lens, 12 elements, 29 to 106.1 mm, f/4.6 to 5.84

- lens: US5504626A/embodiment-6
- source: US5504626A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 106.1
- f_number: 4.6 to 5.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
vari-focal ratio". It has 12 elements and one aspheric surface. The focal length is 29 to 106.1 mm
at f/4.6 to 5.84. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.6 | not given | 29.8936 | 19.0902 | 2.4 | 17.4007 | 39.519486 |
| 2 | 55.5 | 5.2 | not given | 6.248 | 10.5626 | 5.8112 | 9.653 | 60.255333 |
| 3 | 106.1 | 5.84 | not given | 1.3 | 1.1398 | 11.1709 | 1.8 | 93.830923 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.4009 | 2 | 1.7725 | element 1 |
| 2 | 28.3099 | 6.357 | air |  |
| 3 | -1741.7009 | 1.8 | 1.72916 / 54.68 | element 2 |
| 4 | 44.611 | 0.15 | air |  |
| 5 | 35.2409 | 4.4 | 1.80518 / 25.43 | element 3 |
| 6 | 122.9933 | d6 | air |  |
| 7 | 91.8836 | 1.7 | 1.50137 / 56.4 | element 4 |
| 8 | 32.9729 | 2.2 | 1.59551 / 39.21 | element 5 |
| 9 | 45.9615 | d9 | air |  |
| 10 | 45.45 | 1.5 | 1.84666 / 23.78 | element 6 |
| 11 | 21.1952 | 6.5 | 1.713 / 53.84 | element 7 |
| 12 | -93.3673 | 0.15 | air |  |
| 13 | 24.0892 | 4.85 | 1.48749 / 70.2 | element 8 |
| 14 | 2165.9834 | d14 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | -103.6729 | 3.5 | 1.80518 / 25.43 | element 9 |
| 17 | -17.5111 | 1.4 | 1.762 / 40.1 | element 10 |
| 18 | 41.545 | d18 | air |  |
| 19 | 94.5278 | 4 | 1.56873 / 63.16 | element 11 |
| 20 | -44.4293 | 0.15 | air | asphere |
| 21 | -106.8472 | 1.6 | 1.80518 / 25.43 | element 12 |
| 22 | 225.3169 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | 1.7523E-05 | 3.8813E-09 | 6.013E-10 | -2.7031E-12 | -3.123E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.52 | mm | 0.158 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55.5 | mm | 0.222 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.256 | mm | 0.241 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 106.1 | mm | 0.424 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 93.833 | mm | 0.375 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
