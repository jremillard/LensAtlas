# Zoom lens, 9 elements, 6.1 to 17.993 mm, f/3.06 to 3.94

- lens: US7848030B2/embodiment-14
- source: US7848030B2
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 17.993
- f_number: 3.06 to 3.94
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using image forming optical system". It has 9 elements and 4 aspheric
surfaces. The focal length is 6.1 to 17.993 mm at f/3.06 to 3.94. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d10 | d11 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 3.06 | not given | 13.91 | 0.46 | 1.34 | 6.23 | 5.33 | 1.36 |
| 2 | 13.42 | 3.21 | not given | 3.96 | 12.72 | 2.96 | 4.96 | 2.26 | 1.36 |
| 3 | 17.993 | 3.94 | not given | 0.51 | 14.27 | 8.18 | 3.09 | 1.09 | 1.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.073 | 0.9 | 1.74738 / 38.67 | element 1 |
| 2 | 9.328 | 3.67 | air |  |
| 3 | infinity | 10 | 1.88 / 41 |  |
| 4 | infinity | 0.72 | air |  |
| 5 | -55.494 | 2.2 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -11.72 | 5.54 | 1.51633 / 64.14 | element 3 |
| 7 | 30.291 | d7 | air |  |
| 8 | 16.684 | 6.34 | 1.69397 / 56.88 | element 4, asphere |
| 9 | -12 | 0.9 | 1.84465 / 25.34 | element 5 |
| 10 | -25.607 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -19.599 | 0.9 | 1.52152 / 63.05 | element 6 |
| 13 | 6.828 | 1.49 | 1.81464 / 45.43 | element 7 |
| 14 | 17.305 | d14 | air |  |
| 15 | 25.754 | 5.67 | 1.56907 / 71.31 | element 8, asphere |
| 16 | -6.2 | 0.35 | 1.65228 / 12.75 | element 9 |
| 17 | -8.121 | d17 | air | asphere |
| 18 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 1.59251E-05 | 4.32015E-07 |
| 8 | 0 | -3.16339E-05 | -1.13143E-07 |
| 15 | 0 | -7.25293E-04 | -2.99773E-05 |
| 17 | 0 | -1.43049E-04 | -5.80127E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 13.42 | mm | 0.0537 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 17.993 | mm | 0.072 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
