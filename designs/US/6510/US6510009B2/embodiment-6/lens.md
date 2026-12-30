# Zoom lens, 6 elements, 29 to 77.4 mm, f/5.7 to 10.2

- lens: US6510009B2/embodiment-6
- source: US6510009B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.4
- f_number: 5.7 to 10.2
- half_field_deg: 37.9 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens and photographing
apparatus using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 29 to 77.4
mm at f/5.7 to 10.2, with a half field of 37.9 to 15.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 29 | 5.7 | 37.9 | 12.77941 | 6.481919 |
| 2 | 41.8 | 7.6 | 28 | 7.69942 | 19.726034 |
| 3 | 77.4 | 10.2 | 15.8 | 2.41129 | 56.525866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.8564 | 3.1663 | 1.79952 / 42.22 | element 1 |
| 2 | 25.7838 | 0.2463 | air |  |
| 3 | 27.6541 | 2.1289 | 1.52542 / 55.78 | element 2 |
| 4 | 40.1702 | 0.4329 | air | asphere |
| 5 | 31.0049 | 2.9066 | 1.51633 / 64.14 | element 3 |
| 6 | -25.7932 | 0.2892 | air |  |
| 7 | 55.4266 | 7.5628 | 1.48749 / 70.23 | element 4 |
| 8 | -12.1423 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -40.6204 | 2.9057 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -28.0454 | 6.119 | air |  |
| 12 | -10.2107 | 1.8 | 1.7432 / 49.34 | element 6 |
| 13 | -37.885 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.908E-04 | 6.4615E-07 | 1.7481E-08 |
| 10 | 0 | 5.7705E-05 | 2.3098E-07 | 4.1942E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.48185 | mm | 0.0259 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 41.8 | mm | 0.167 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.72581 | mm | 0.0789 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.52462 | mm | 0.226 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
