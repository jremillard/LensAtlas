# Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12

- lens: US6429979B2/embodiment-4
- source: US6429979B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 112
- f_number: 5.2 to 12
- half_field_deg: 36.7 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 29 to 112 mm at f/5.2 to 12, with a half field
of 36.7 to 10.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 29 | 5.2 | 36.7 | 3.05 | 11.39 | 8.43523 |
| 2 | 112 | 12 | 10.9 | 0.25 | 3.01 | 75.794335 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.417 | 1.2 | 1.7433 / 49.3 | element 1 |
| 2 | 48.529 | 1.9 | 1.65917 / 32.3 | element 2 |
| 3 | -97.703 | d3 | air | asphere |
| 4 | 15.956 | 4.06 | 1.48749 / 70.2 | element 3 |
| 5 | -10.901 | 1.5 | 1.84204 / 32.3 | element 4 |
| 6 | -52.374 | 0.88 | air |  |
| 7 | 52.891 | 2.83 | 1.73077 / 40.5 | element 5 |
| 8 | -18.318 | d8 | air | asphere |
| 9 | -50.943 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -21.717 | 4.55 | air |  |
| 11 | -10.024 | 1.4 | 1.80238 / 45.9 | element 7 |
| 12 | -87.799 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.653E-06 | -1.7E-07 | 0 |
| 8 | 0 | 6.172E-05 | 8.952E-09 | 8.233E-10 |
| 9 | 0 | 5.891E-05 | -1.232E-07 | 6.298E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.45 | mm | 0.0338 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 112 | mm | 0.448 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76.08 | mm | 0.304 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
