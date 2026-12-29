# Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.1 to 3.78

- lens: US6728482B2/example-1
- source: US6728482B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.1 to 3.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 7 elements and 5 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2.1 to 3.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.1 | not given | 11.029 | 1.37 | 4.129 | 0.7509651 |
| 2 | 7.9 | 2.86 | not given | 3.671 | 6.91 | 3.385 | 1.030376 |
| 3 | 12.9 | 3.78 | not given | 0.998 | 12.832 | 2.697 | 0.7561721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.891 | 0.8 | 1.51742 / 52.41 | element 1 |
| 2 | 11.659 | 1.65 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.82 |  |
| 4 | infinity | 1.5 | air |  |
| 5 | 35.321 | 0.8 | 1.522 / 52.2 | element 2, asphere |
| 6 | 4.893 | 1.276 | air | asphere |
| 7 | 7.568 | 2 | 1.84666 / 23.82 | element 3 |
| 8 | 12.453 | d8 | air |  |
| 9 | infinity | 0.65 | air | stop |
| 10 | 5.991 | 4.909 | 1.7545 / 51.57 | element 4 |
| 11 | -9.32 | 0.01 | 1.514 / 42.83 | element 5 |
| 12 | -9.32 | 1.4 | 1.84666 / 23.82 | element 6 |
| 13 | 26.705 | d13 | air | asphere |
| 14 | -16.667 | 3.678 | 1.5251 / 56.38 | element 7, asphere |
| 15 | -6.042 | d15 | air | asphere |
| 16 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.3313297E-04 | -1.0070798E-04 | 8.412683E-06 | -2.6384097E-07 |
| 6 | 0 | -3.0789841E-04 | -1.1170196E-04 | 6.6705245E-06 | -2.4941305E-07 |
| 13 | 0 | 1.5633769E-03 | 5.1050129E-05 | 2.4266581E-07 | 6.7988002E-07 |
| 14 | 0 | -1.2218564E-03 | 2.5134426E-04 | -5.3931767E-05 | 4.379432E-06 |
| 15 | 0 | 9.4953834E-04 | -2.7258786E-05 | 2.8920117E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 8.43218). The
  patent prints spaces for this position that do not give them.
