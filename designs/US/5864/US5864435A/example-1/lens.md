# Zoom lens, 7 elements, 28.98 to 53.84 mm, f/4.63 to 7.78

- lens: US5864435A/example-1
- source: US5864435A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.98 to 53.84
- f_number: 4.63 to 7.78
- half_field_deg: 36.6 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Compact wide-angle zoom lens". It has 7
elements and 4 aspheric surfaces. The focal length is 28.98 to 53.84 mm at f/4.63 to 7.78, with a
half field of 36.6 to 22.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 28.98 | 4.63 | 36.6 | 7.55 | 9.984108 |
| 2 | 53.84 | 7.78 | 22.1 | 2.85 | 33.795128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.739 | 1.42 | 1.80247 / 33.74 | element 1, asphere |
| 2 | 499.99 | 0.93 | air | asphere |
| 3 | 384615.385 | 1.1 | 1.57427 / 52.38 | element 2 |
| 4 | 16.563 | 2.54 | 1.59401 / 55.96 | element 3 |
| 5 | -34.258 | 0.75 | air |  |
| 6 | 50 | 3.08 | 1.48749 / 70.4 | element 4 |
| 7 | -9.256 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -59.739 | 1.8 | 1.4902 / 57.49 | element 5, asphere |
| 10 | -88.981 | 0.4 | air | asphere |
| 11 | -58.092 | 1.85 | 1.77517 / 26.24 | element 6 |
| 12 | -34.854 | 3.42 | air |  |
| 13 | -7.741 | 1.1 | 1.80165 / 44.04 | element 7 |
| 14 | -22.328 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.68304647 | 1.4893935E-04 | 1.8858483E-06 | -5.4474482E-08 | -9.6623714E-10 |
| 2 | 0.0010702 | 4.4879218E-04 | 5.1685176E-06 | 7.6598626E-08 | -1.5885633E-09 |
| 9 | -0.10705722 | 1.9929142E-04 | 3.1515057E-06 | 7.1395412E-09 | -1.5814644E-11 |
| 10 | -0.0000607 | 5.7075468E-05 | 9.1008351E-07 | 2.4013161E-08 | -1.4017132E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.84 | mm | 0.215 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the angles the other way round, the smaller one for the short focal
  length. That is a misprint, and they are exchanged here.
