# Zoom lens, 6 elements, 28.5 to 78.5 mm, f/4.1 to 6.6

- lens: US5455714A/embodiment-3
- source: US5455714A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 78.5
- f_number: 4.1 to 6.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 28.5 to 78.5 mm at f/4.1 to 6.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 4.1 | not given | 12 | 13.546 | 8.399163 |
| 2 | 47.3 | 5.4 | not given | 5.25 | 7.343 | 26.2998 |
| 3 | 78.5 | 6.6 | not given | 2 | 2.2 | 57.773232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -252.01 | 1.4 | 1.7545 / 51.57 | element 1, asphere |
| 2 | 31.662 | 1 | air | asphere |
| 3 | 23.99 | 2.2 | 1.84666 / 23.82 | element 2 |
| 4 | 31.545 | d4 | air |  |
| 5 | 16.428 | 1.8 | 1.8335 / 21 | element 3 |
| 6 | 11.919 | 1 | air |  |
| 7 | 13.564 | 4.7 | 1.5817 / 69.75 | element 4, asphere |
| 8 | -22.068 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -28.125 | 2.8 | 1.84666 / 23.82 | element 5, asphere |
| 11 | -20.904 | 3.3 | air | asphere |
| 12 | -15.831 | 1.1 | 1.67 / 57.07 | element 6 |
| 13 | 397.919 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.9744E-04 | 3.5745E-06 | -2.1492E-08 | 7.4218E-11 | -1.1266E-13 |
| 2 | 0 | -2.9995E-04 | 4.2036E-06 | -2.6961E-08 | 1.0283E-10 | -8.6537E-14 |
| 7 | 0 | -3.5065E-05 | -3.8185E-07 | 1.4771E-08 | -6.5331E-12 | -1.7435E-12 |
| 8 | 0 | 1.5999E-05 | -6.9678E-07 | 2.2552E-08 | -2.7314E-11 | -2.9684E-12 |
| 10 | 0 | 1.1498E-04 | -3.9348E-08 | 5.5384E-08 | -6.5697E-10 | 1.8701E-12 |
| 11 | 0 | 1.0556E-04 | 6.0116E-07 | 8.1346E-09 | 4.3543E-10 | -4.3959E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 47.3 | mm | 0.189 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 78.5 | mm | 0.314 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
