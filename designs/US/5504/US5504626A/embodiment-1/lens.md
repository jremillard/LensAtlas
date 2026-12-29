# Zoom lens, 13 elements, 28.8 to 106 mm, f/4.6 to 5.84

- lens: US5504626A/embodiment-1
- source: US5504626A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 106
- f_number: 4.6 to 5.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
vari-focal ratio". It has 13 elements and one aspheric surface. The focal length is 28.8 to 106 mm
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

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 12.6861 | 33.6506 | 1.5 | 13.0293 | 38.201111 |
| 2 | 55.3 | 5.2 | not given | 10.668 | 6.9961 | 6.6764 | 7.839 | 51.617216 |
| 3 | 106 | 5.84 | not given | 1.3 | 2.3777 | 10.151 | 1.5 | 83.299491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.7323 | 1.98 | 1.7859 / 44.18 | element 1 |
| 2 | 25.6832 | 7.053 | air |  |
| 3 | -262.511 | 1.738 | 1.72916 / 54.68 | element 2 |
| 4 | 50.6163 | 0.15 | air |  |
| 5 | 36.3305 | 4.463 | 1.84666 / 23.78 | element 3 |
| 6 | 128.9026 | d6 | air |  |
| 7 | 41.5099 | 2 | 1.48749 / 70.2 | element 4 |
| 8 | 34.7527 | d8 | air |  |
| 9 | 51.6592 | 1.5 | 1.84666 / 23.88 | element 5 |
| 10 | 21.5382 | 6.318 | 1.72916 / 54.68 | element 6 |
| 11 | -102.5377 | 0.15 | air |  |
| 12 | 27.069 | 4.857 | 1.48749 / 70.2 | element 7 |
| 13 | -255.0295 | d13 | air |  |
| 14 | infinity | 1.745 | air | stop |
| 15 | -579.1368 | 3.469 | 1.78472 / 25.68 | element 8 |
| 16 | -19.8029 | 1.5 | 1.7859 / 44.18 | element 9 |
| 17 | 57.025 | 1.158 | air |  |
| 18 | -88.3583 | 1.485 | 1.7859 / 44.18 | element 10 |
| 19 | 108.8552 | d19 | air |  |
| 20 | 68.6007 | 3.679 | 1.6968 / 55.52 | element 11 |
| 21 | -42.3806 | 0.15 | air |  |
| 22 | 35.3336 | 4.749 | 1.55232 / 63.75 | element 12 |
| 23 | -39.8426 | 0.059 | air |  |
| 24 | -38.6416 | 1.8 | 1.8044 / 39.58 | element 13, asphere |
| 25 | 32.1582 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 0 | -9.7947E-06 | -1.081E-08 | 1.1514E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.201 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55.3 | mm | 0.221 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.617 | mm | 0.206 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 106 | mm | 0.424 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.299 | mm | 0.333 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
