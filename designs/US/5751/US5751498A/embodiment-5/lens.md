# Zoom lens, 7 elements, 29.05 to 83 mm, f/3.6 to 10.3

- lens: US5751498A/embodiment-5
- source: US5751498A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.05 to 83
- f_number: 3.6 to 10.3
- half_field_deg: 30.1 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and one aspheric surface. The focal length is 29.05 to 83 mm at f/3.6 to 10.3, with a half
field of 30.1 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.75 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 29.05 | 3.6 | 30.1 | 9.53 | 7.025841 |
| 2 | 50 | 6.2 | 18.9 | 4.77 | 24.68828 |
| 3 | 83 | 10.3 | 11.7 | 2.15 | 52.459989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.99 | 2 | 1.51742 / 52.4 | element 1 |
| 2 | 96.284 | 1.2 | air |  |
| 3 | -14.173 | 3.82 | 1.83481 / 42.7 | element 2 |
| 4 | -348.482 | 0.2 | air |  |
| 5 | 227.735 | 3.24 | 1.48749 / 70.2 | element 3 |
| 6 | -14.069 | 0.1 | air |  |
| 7 | 27.577 | 3.49 | 1.52249 / 59.8 | element 4 |
| 8 | -8.441 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | -14.395 | d9 | air |  |
| 10 | -36.588 | 2.16 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -21.65 | 3.76 | air |  |
| 12 | -7.65 | 1.5 | 1.6968 / 55.5 | element 7 |
| 13 | -41.75 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.4756E-04 | 6.835E-07 | 3.0229E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.05 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.03 | mm | 0.0281 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.68 | mm | 0.0987 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.48 | mm | 0.21 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
