# Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84

- lens: US5504626A/embodiment-5
- source: US5504626A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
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
vari-focal ratio". It has 11 elements and one aspheric surface. The focal length is 29 to 106.1 mm
at f/4.6 to 5.84. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.6 | not given | 30.011 | 18.507 | 2.8 | 17.291 | 39.358324 |
| 2 | 55.5 | 5.2 | not given | 6.248 | 10.855 | 6.159 | 9.692 | 60.192065 |
| 3 | 106.1 | 5.84 | not given | 1.3 | 1.445 | 11.997 | 1.8 | 92.268901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.7242 | 2.2 | 1.7432 / 49.31 | element 1 |
| 2 | 27.0438 | 7.095 | air |  |
| 3 | -396.51 | 1.9 | 1.757 / 47.87 | element 2 |
| 4 | 47.8515 | 0.15 | air |  |
| 5 | 36.7245 | 4.5 | 1.84666 / 23.78 | element 3 |
| 6 | 124.1468 | d6 | air |  |
| 7 | 70.6094 | 2 | 1.48749 / 70.2 | element 4 |
| 8 | 42.979 | d8 | air |  |
| 9 | 44.5625 | 1.5 | 1.84666 / 23.78 | element 5 |
| 10 | 21.8587 | 6.5 | 1.713 / 53.84 | element 6 |
| 11 | -92.4738 | 0.15 | air |  |
| 12 | 24.7297 | 4.85 | 1.48749 / 70.2 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | -99.3764 | 3.5 | 1.80518 / 25.43 | element 8 |
| 16 | -18.1253 | 1.4 | 1.762 / 40.1 | element 9 |
| 17 | 41.0559 | d17 | air |  |
| 18 | 80.3935 | 4 | 1.53996 / 59.57 | element 10 |
| 19 | -39.4301 | 0.15 | air | asphere |
| 20 | -91.1226 | 1.6 | 1.80518 / 25.43 | element 11 |
| 21 | 209.5212 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | 1.9283E-05 | 1.244E-08 | 5.6478E-10 | -3.643E-12 | 3.7243E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.358 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55.5 | mm | 0.222 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.193 | mm | 0.241 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 106.1 | mm | 0.424 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.271 | mm | 0.369 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
