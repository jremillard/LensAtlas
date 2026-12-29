# Zoom lens, 8 elements, 29 to 78 mm, f/4.1 to 10.5

- lens: US6172819B1/embodiment-1
- source: US6172819B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78
- f_number: 4.1 to 10.5
- half_field_deg: 30 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 29 to 78 mm at f/4.1 to 10.5, with a half
field of 30 to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 30 | 7.3 | 6.959124 |
| 2 | 50 | 7 | 18.9 | 3.73 | 23.298268 |
| 3 | 78 | 10.5 | 12.4 | 1.96 | 45.082317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.042 | 2.08 | 1.58267 / 46.6 | element 1 |
| 2 | 61.07 | 0.95 | air |  |
| 3 | -11.891 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 46.58 | 0.72 | air |  |
| 5 | 43.3 | 3.18 | 1.51633 / 64.1 | element 3 |
| 6 | -11.525 | 0.2 | air |  |
| 7 | 31.747 | 3.58 | 1.58267 / 46.4 | element 4 |
| 8 | -7.056 | 1.2 | 1.834 / 37.2 | element 5 |
| 9 | -12.69 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -23.588 | 1.92 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -12.107 | 2.09 | air | 11 in the patent |
| 13 | -9.471 | 1.2 | 1.804 / 46.6 | 12 in the patent, element 7 |
| 14 | -19.023 | 1.65 | air | 13 in the patent |
| 15 | -9.68 | 1.5 | 1.83481 / 42.7 | 14 in the patent, element 8 |
| 16 | -28.8 | d16 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 7.487E-05 | 2.677E-06 | -2.21E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.96 | mm | 0.0278 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.09 | mm | 0.18 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
