# Zoom lens, 5 elements, 39 to 68 mm, f/5 to 8.7

- lens: US5663838A/embodiment-2
- source: US5663838A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 5 to 8.7
- half_field_deg: 28.7 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 39 to 68 mm at f/5 to 8.7, with a half field
of 28.7 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.7 | 13.77 | 14.321274 |
| 2 | 50 | 6.4 | 23.3 | 8.88 | 26.993386 |
| 3 | 68 | 8.7 | 17.7 | 4.29 | 47.709911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.572 | 1.49 | 1.7495 / 35.3 | element 1 |
| 2 | 200.61 | 0.79 | air |  |
| 3 | 34.116 | 1.59 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 22.828 | 3.39 | air |  |
| 5 | 37.067 | 5.98 | 1.48749 / 70.2 | element 3 |
| 6 | -12.051 | d6 | air |  |
| 7 | -99.292 | 3.19 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -23.207 | 3.79 | air |  |
| 9 | -11.51 | 1.69 | 1.62004 / 36.3 | element 5 |
| 10 | 837.198 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.4899E-04 | -1.0903E-06 | 0 |
| 7 | 0 | 3.7025E-05 | 4.1668E-08 | 1.9195E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.33 | mm | 0.0573 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.03 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.81 | mm | 0.191 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
