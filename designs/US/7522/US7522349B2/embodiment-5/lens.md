# Zoom lens, 9 elements, 4.72 to 23.62 mm, f/2.7 to 5

- lens: US7522349B2/embodiment-5
- source: US7522349B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.72 to 23.62
- f_number: 2.7 to 5
- half_field_deg: 38.8 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 9 elements and
3 aspheric surfaces. The focal length is 4.72 to 23.62 mm at f/2.7 to 5, with a half field of 38.8
to 8.7 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | s9 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.72 | 2.7 | 38.8 | 0.5 | 14.79 | 13.89 | 4.9 | 0.487516 |
| 2 | 10.75 | 3.5 | 18.3 | 8.25 | 7.04 | 6.14 | 10.08 | 0.487525 |
| 3 | 23.62 | 5 | 8.7 | 13.22 | 2.08 | 1.18 | 19.17 | 0.473387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.002 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.803 | 3.33 | 1.72916 / 54.7 | element 2 |
| 3 | 373.296 | d3 | air |  |
| 4 | 23.789 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 5.598 | 3.35 | air |  |
| 6 | -12.756 | 1 | 1.8061 / 40.9 | element 4, asphere |
| 7 | 18.929 | 0.51 | air |  |
| 8 | 17.271 | 2.2 | 1.84666 / 23.8 | element 5 |
| 9 | -24.65 | d9 | air |  |
| 10 | 7.685 | 2.9 | 1.58913 / 61.2 | element 6, asphere |
| 11 | -12.115 | 0.1 | air | asphere |
| 12 | 6.056 | 1.58 | 1.48749 / 70.2 | element 7 |
| 13 | 12.666 | 0.8 | 1.84666 / 23.8 | element 8 |
| 14 | 4.096 | d14 | air |  |
| 15 | 10.699 | 2.5 | 1.58913 / 61.2 | element 9 |
| 16 | -100.766 | 2.2 | air |  |
| 17 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.61 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.514E-04 | -1.2182E-05 | 6.7665E-07 | -1.6395E-08 |
| 10 | 0 | -7.6456E-04 | -6.7663E-06 | -2.4541E-06 | 0 |
| 11 | 0 | -2.06E-04 | -7.5827E-06 | -2.03E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.72 | mm | 0.0189 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.75 | mm | 0.043 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 23.62 | mm | 0.0945 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints fB = 0.00 for all positions. The focus lies further behind the last plate, at
  the distance in the table, so the image plane is not at the plate.
- Stop: the patent puts it 0.9 in front of surface 10.
