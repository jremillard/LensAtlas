# Zoom lens, 7 elements, 28.9 to 89.1 mm, f/5.7 to 11.7

- lens: US6510009B2/embodiment-3
- source: US6510009B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 89.1
- f_number: 5.7 to 11.7
- half_field_deg: 38.1 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens and photographing
apparatus using the same". It has 7 elements and one aspheric surface. The focal length is 28.9 to
89.1 mm at f/5.7 to 11.7, with a half field of 38.1 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.9 | 5.7 | 38.1 | 13.20496 | 7.180977 |
| 2 | 45.7 | 8.5 | 26 | 6.77787 | 25.254541 |
| 3 | 89.1 | 11.7 | 13.8 | 1.4 | 71.882221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.5501 | 2.9429 | 1.79952 / 42.22 | element 1 |
| 2 | 28.6624 | 0.6164 | air |  |
| 3 | 24.5193 | 2.3 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 44.4142 | 0.4471 | air |  |
| 5 | 68.1178 | 4.3295 | 1.48749 / 70.23 | element 3 |
| 6 | -21.0738 | 0.3 | air |  |
| 7 | 54.2094 | 5.4283 | 1.48749 / 70.23 | element 4 |
| 8 | -13.3 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -228.6806 | 4.0389 | 1.48749 / 70.23 | element 5 |
| 11 | -15.6666 | 0.3 | air |  |
| 12 | -23.4751 | 1.1 | 1.6968 / 55.53 | element 6 |
| 13 | -104.9397 | 4.1325 | air |  |
| 14 | -12 | 1.8 | 1.6968 / 55.53 | element 7 |
| 15 | -97.7837 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.8091E-04 | -1.4262E-06 | -6.2784E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.18081 | mm | 0.0287 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 45.7 | mm | 0.183 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.25387 | mm | 0.101 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 89.1 | mm | 0.356 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.8785 | mm | 0.288 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
