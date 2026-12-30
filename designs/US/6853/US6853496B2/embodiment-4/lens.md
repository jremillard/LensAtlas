# Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5

- lens: US6853496B2/embodiment-4
- source: US6853496B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 8 to 38
- f_number: 2.8 to 4.5
- half_field_deg: 31.8 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 8 to 38 mm at f/2.8 to 4.5, with a half field of 31.8 to 6.9
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 31.8 | 0.9 | 22.3 | 21.33 | 9.02 | 1.91 |
| 2 | 12 | 3.4 | 21.2 | 5.77 | 17.26 | 16.29 | 13.18 | 0.6 |
| 3 | 18 | 3.8 | 14.2 | 11.06 | 12.14 | 11.17 | 16.22 | 0.47 |
| 4 | 38 | 4.5 | 6.9 | 20.24 | 2.91 | 1.94 | 21.07 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.876 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.378 | 3.24 | 1.72916 / 54.7 | element 2 |
| 3 | 577.538 | d3 | air |  |
| 4 | 83.1 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 8.898 | 3.41 | air |  |
| 6 | -20.543 | 0.8 | 1.72916 / 54.7 | element 4 |
| 7 | 92.199 | 0.79 | air |  |
| 8 | 22.933 | 2.35 | 1.84666 / 23.8 | element 5 |
| 9 | -117.115 | d9 | air |  |
| 10 | 9.483 | 3.17 | 1.58636 / 60.9 | element 6, asphere |
| 11 | -29.178 | 0.1 | air | asphere |
| 12 | 6.865 | 2.22 | 1.48749 / 70.2 | element 7 |
| 13 | 13.754 | 1.49 | 1.84666 / 23.8 | element 8 |
| 14 | 4.853 | d14 | air |  |
| 15 | 22.124 | 2.8 | 1.6968 / 55.5 | element 9 |
| 16 | -48.024 | d16 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -6.4631E-05 | 1.0135E-06 | 7.3294E-08 |
| 11 | 0 | 1.6335E-04 | 1.9595E-06 | 8.9576E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 38 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent says that the stop is 0.97 mm in front of surface 10. s9 is the space d9 less these
  0.97 mm.
