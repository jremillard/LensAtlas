# Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6

- lens: US4711533A/embodiment-1
- source: US4711533A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 67.7
- f_number: 2.9 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Standard zoom lens system having a large
aperture ratio". It has 9 elements and one aspheric surface. The focal length is 35.9 to 67.7 mm at
f/2.9 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 35.9 | 2.9 | not given | 47.161 | 46.151059 |
| 2 | 50 | not given | not given | 19.305 | 54.828177 |
| 3 | 67.7 | 3.6 | not given | 0.8 | 65.690626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.6747 | 2.15 | 1.72916 / 54.68 | element 1 |
| 2 | 30.0009 | 9.003 | air |  |
| 3 | -216.674 | 1.83 | 1.6583 / 57.33 | element 2 |
| 4 | 50.7501 | 4.429 | air |  |
| 5 | 49.6999 | 4.3 | 1.8044 / 39.58 | element 3 |
| 6 | 480.7704 | d6 | air |  |
| 7 | 60.0885 | 2 | 1.49216 / 57.5 | element 4, asphere |
| 8 | 79.4305 | 0.1 | air |  |
| 9 | 32.5256 | 5.2 | 1.617 / 62.79 | element 5 |
| 10 | -92.2789 | 3.326 | air |  |
| 11 | 50.7888 | 4.005 | 1.7432 / 49.31 | element 6 |
| 12 | -50.2872 | 1.3 | 1.7495 / 35.27 | element 7 |
| 13 | 81.1312 | 3.008 | air |  |
| 14 | 746.4308 | 1 | 1.7552 / 27.51 | element 8 |
| 15 | 23.3372 | 4.5 | air |  |
| 16 | -89.8587 | 3.3 | 1.6668 / 33.04 | element 9 |
| 17 | -29.6676 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -8.5518E-06 | -5.6789E-09 | -4.4326E-12 | -1.6044E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is in the rear lens group (surfaces 7 to 17), behind the
  aspheric surface. The table does not give its place.
