# Zoom lens, 8 elements, 6.608 to 19.098 mm, f/2.03 to 2.91

- lens: US6185048B1/example-12
- source: US6185048B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.608 to 19.098
- f_number: 2.03 to 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 6.608 to 19.098 mm at f/2.03 to 2.91. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.608 | 2.03 | not given | 1 | 16.2 | 8.66 | 3.46 | 7.54641 |
| 2 | 11.27 | 2.36 | not given | 9.66 | 7.55 | 5.46 | 5 | 9.156875 |
| 3 | 19.098 | 2.91 | not given | 15.8 | 1.5 | 1.5 | 5.71 | 12.405702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.688 | 4.14 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 21.75 | 1.25 | 1.84666 / 23.78 | element 2 |
| 4 | 8.054 | 5.45 | air |  |
| 5 | -27.511 | 1 | 1.48749 / 70.23 | element 3 |
| 6 | 10.412 | 4.5 | 1.84666 / 23.78 | element 4 |
| 7 | 40.55 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 17.583 | 3.42 | 1.58913 / 61.3 | element 5, asphere |
| 10 | -35.67 | 0.2 | air |  |
| 11 | 9.39 | 4.35 | 1.7725 / 49.6 | element 6 |
| 12 | 87.943 | 0.9 | 1.84666 / 23.78 | element 7 |
| 13 | 6.609 | d13 | air |  |
| 14 | 13.553 | 3.28 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -30.808 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -4.66054E-05 | -1.33346E-06 | 6.88261E-08 | -1.18171E-09 | 1.21868E-12 |
| 14 | 0 | -9.93375E-05 | -9.76311E-07 | 3.21037E-07 | -1.95172E-08 | 3.74139E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.608 | mm | 0.0264 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 11.27 | mm | 0.0451 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 19.098 | mm | 0.0764 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
