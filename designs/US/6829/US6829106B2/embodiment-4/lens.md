# Zoom lens, 9 elements, 28.5 to 169.98 mm, f/5.5 to 13.2

- lens: US6829106B2/embodiment-4
- source: US6829106B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 169.98
- f_number: 5.5 to 13.2
- half_field_deg: 35.9 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 28.5 to 169.98 mm at f/5.5 to 13.2, with a
half field of 35.9 to 7.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.5 | 35.9 | 2.4 | 2.77 | 11.73 | 8.219199 |
| 2 | 71.09 | 11.3 | 17.1 | 4.19 | 2.77 | 3.14 | 47.797993 |
| 3 | 113.02 | 9.4 | 10.5 | 18.43 | 0.2 | 3.42 | 50.316379 |
| 4 | 169.98 | 13.2 | 7.2 | 17.45 | 0.2 | 1.73 | 86.967427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.222 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -36.849 | 0.1 | air |  |
| 3 | 38.017 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -59.475 | d4 | air |  |
| 5 | -13.5 | 0.8 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 12.518 | 2.18 | 1.80518 / 25.4 | element 4 |
| 7 | 52.375 | d7 | air |  |
| 8 | 12.342 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 8.54 | 3.28 | 1.48749 / 70.2 | element 6 |
| 10 | -29.218 | 0.33 | air | asphere |
| 11 | 25.206 | 2.3 | 1.48749 / 70.2 | element 7 |
| 12 | -21.633 | d12 | air |  |
| 13 | -82.609 | 3.32 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -18.245 | 2.98 | air | asphere |
| 15 | -9.186 | 1.4 | 1.72916 / 54.7 | element 9 |
| 16 | 540.343 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 6.2834E-05 | 2.8181E-07 | 6.9519E-10 |
| 10 | 0 | 9.7406E-05 | 1.1065E-06 | -8.0836E-10 |
| 13 | 0 | -1.0939E-05 | 2.2442E-06 | 5.2504E-09 |
| 14 | 0 | -8.3039E-05 | 1.6E-06 | 5.7422E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.22 | mm | 0.0329 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 71.09 | mm | 0.284 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.8 | mm | 0.191 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 113.02 | mm | 0.452 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.29 | mm | 0.201 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 169.98 | mm | 0.68 | printed | lens table of Embodiment 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 86.92 | mm | 0.348 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
