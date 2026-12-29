# Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9

- lens: US6757108B2/embodiment-2
- source: US6757108B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77
- f_number: 3.3 to 5.9
- half_field_deg: 38.2 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 29 to 77 mm at f/3.3 to 5.9, with a half field of 38.2 to 15.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 29 | 3.3 | 38.2 | 31.97 | 43.95795 |
| 2 | 40.65 | 4 | 28.4 | 17.83 | 54.04713 |
| 3 | 77 | 5.9 | 15.7 | 1.2 | 85.55509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.964 | 1.2 | 1.72342 / 38 | element 1 |
| 2 | 19.092 | 5.48 | air |  |
| 3 | 39.411 | 1 | 1.60311 / 60.7 | element 2 |
| 4 | 20.339 | 4.15 | air |  |
| 5 | 32.831 | 4.11 | 1.78472 / 25.7 | element 3 |
| 6 | 100.706 | 0.2 | air |  |
| 7 | 91.6 | 1.8 | 1.52538 / 56.3 | element 4 |
| 8 | 52.697 | d8 | air | asphere |
| 9 | 30.488 | 2.98 | 1.62299 / 58.2 | element 5 |
| 10 | -1378.414 | 0.1 | air |  |
| 11 | 19.895 | 3.33 | 1.56883 / 56.3 | element 6 |
| 12 | 76.761 | 2.81 | air |  |
| 13 | -153.487 | 5.58 | 1.71736 / 29.5 | element 7 |
| 14 | 15.603 | 1.15 | air |  |
| 15 | 29.769 | 5 | 1.51742 / 52.4 | element 8 |
| 16 | -36.095 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.6147E-05 | -2.6675E-08 | 1.3573E-11 | -3.2468E-13 | 1.8136E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40.65 | mm | 0.163 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.97 | mm | 0.176 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.06 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 85.57 | mm | 0.342 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
