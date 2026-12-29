# Zoom lens, 9 elements, 1 to 2.837 mm, f/2.59 to 4.22

- lens: US6304389B1/embodiment-5
- source: US6304389B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.837
- f_number: 2.59 to 4.22
- half_field_deg: 31.1 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 9
elements and one aspheric surface. The focal length is 1 to 2.837 mm at f/2.59 to 4.22, with a half
field of 31.1 to 11.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.59 | 31.1 | 2.45187 | 0.31041 | 0.305741 |
| 2 | 1.456 | 3 | 21.525 | 1.4419 | 0.85279 | 0.305689 |
| 3 | 2.837 | 4.22 | 11.015 | 0.36459 | 2.49435 | 0.305468 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9586 | 0.1578 | 1.804 / 46.58 | element 1 |
| 2 | 1.0963 | 0.3337 | air |  |
| 3 | -7.7454 | 0.1335 | 1.62041 / 60.29 | element 2 |
| 4 | 2.0308 | 0.0728 | air |  |
| 5 | 1.6103 | 0.3034 | 1.84666 / 23.78 | element 3 |
| 6 | 3.7716 | d6 | air |  |
| 7 | infinity | 0.1214 | air | stop |
| 8 | 3.1513 | 0.267 | 1.804 / 46.58 | element 4 |
| 9 | -6.369 | 0.0243 | air |  |
| 10 | 1.3178 | 0.4733 | 1.6393 / 44.89 | element 5 |
| 11 | -1.9806 | 0.4854 | 1.7847 / 26.3 | element 6 |
| 12 | 1.0076 | 0.1092 | air |  |
| 13 | 13.6664 | 0.2366 | 1.48749 / 70.24 | element 7 |
| 14 | -3.6716 | 0.54 | air |  |
| 15 | 2.0634 | 0.2731 | 1.8044 / 39.59 | element 8 |
| 16 | 5.0199 | d16 | air |  |
| 17 | 15.3344 | 0.3034 | 1.66547 / 55.18 | element 9 |
| 18 | -5.0113 | 0.1214 | air | asphere |
| 19 | infinity | 0.4053 | 1.5168 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 9.21138E-02 | -1.07397E-02 | 2.28032E-03 | -3.03751E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.306 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 1.456 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.306 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 2.837 | mm | 0.0113 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.306 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
