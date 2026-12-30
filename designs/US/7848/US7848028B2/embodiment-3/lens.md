# Zoom lens, 12 elements, 1 to 28.155 mm, f/2.88 to 4.37

- lens: US7848028B2/embodiment-3
- source: US7848028B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 28.155
- f_number: 2.88 to 4.37
- half_field_deg: 39.69 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system". It has 12
elements and 6 aspheric surfaces. The focal length is 1 to 28.155 mm at f/2.88 to 4.37, with a half
field of 39.69 to 1.59 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 39.685 | 0.152 | 12.502 | 0.325 | 3.154 | 0.523 | 2.213 | 0.122196 |
| 2 | 4.282 | 3.24 | 10.27 | 5.806 | 3.564 | 1.801 | 1.679 | 1.076 | 3.14 | 0.121732 |
| 3 | 12.64 | 3.31 | 3.605 | 9.926 | 1.156 | 2.907 | 0.572 | 1.822 | 3.494 | 0.122745 |
| 4 | 28.155 | 4.37 | 1.595 | 11.464 | 0.595 | 3.276 | 0.203 | 3.814 | 1.884 | 0.121692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.4618 | 0.284 | 1.90366 / 31.1 | element 1 |
| 2 | 10.0633 | 0.916 | 1.497 / 81.6 | element 2 |
| 3 | -84.046 | 0.041 | air |  |
| 4 | 9.108 | 0.616 | 1.603 / 65.5 | element 3 |
| 5 | 26.3382 | d5 | air |  |
| 6 | 34.0586 | 0.142 | 1.883 / 40.8 | element 4 |
| 7 | 2.7698 | 1.06 | air | asphere |
| 8 | -7.0207 | 0.122 | 1.72 / 50.2 | element 5 |
| 9 | 5.328 | 0.441 | 1.94595 / 18 | element 6 |
| 10 | 22.4923 | d10 | air |  |
| 11 | infinity | 0.223 | air | stop |
| 12 | 4.0624 | 0.52 | 1.6968 / 55.5 | element 7, asphere |
| 13 | -3.3355 | 0.122 | 1.68893 / 31.1 | element 8 |
| 14 | -6.4994 | d14 | air |  |
| 15 | -4.2521 | 0.122 | 1.55332 / 71.7 | element 9, asphere |
| 16 | 114.3704 | d16 | air | asphere |
| 17 | 4.2638 | 0.55 | 1.603 / 65.5 | element 10 |
| 18 | -2.0317 | 0.102 | 1.72047 / 34.7 | element 11 |
| 19 | 3.3746 | d19 | air |  |
| 20 | 3.4342 | 0.594 | 1.618 / 63.4 | element 12, asphere |
| 21 | -4.9943 | d21 | air | asphere |
| 22 | infinity | 0.189 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.64044E-03 | -3.24761E-04 | 6.93382E-05 | -1.80907E-05 |
| 12 | 0.629828 | -6.37542E-03 | 5.33983E-04 | -7.18124E-04 | 2.71215E-04 |
| 15 | 0 | 4.19647E-02 | -1.98669E-02 | 0 | 0 |
| 16 | 0 | 3.47302E-02 | -1.81321E-02 | -1.77656E-03 | 0 |
| 20 | 1.978378 | -1.16973E-02 | -7.20726E-04 | -8.01913E-05 | -1.12751E-04 |
| 21 | 0 | 2.45277E-03 | 2.09185E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.122 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.282 | mm | 0.0171 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.122 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 12.64 | mm | 0.0506 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.122 | mm | 0.00632 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 28.155 | mm | 0.113 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.122 | mm | 0.0141 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
