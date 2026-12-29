# Zoom lens, 5 elements, 39 to 102 mm, f/4 to 10.5

- lens: US5663837A/lens-table-2
- source: US5663837A
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4 to 10.5
- half_field_deg: 28.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 to 102 mm at f/4 to 10.5, with a half field of 28.5 to 12 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 4 | 28.5 | 14.6 | 9.33761 |
| 2 | 65 | 6.7 | 18.3 | 6.48 | 34.68284 |
| 3 | 102 | 10.5 | 12 | 2.056 | 70.79434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.802 | 2.5 | 1.58518 / 30.2 | element 1, asphere |
| 2 | 14.513 | 1.2 | air | asphere |
| 3 | -114.534 | 1.8 | 1.74 / 28.2 | element 2 |
| 4 | 60.723 | 1.8 | air |  |
| 5 | 43.568 | 4 | 1.5168 / 64.1 | element 3 |
| 6 | -11.897 | 1.4 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -28.587 | 2.5 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -18.823 | 4.2 | air |  |
| 10 | -10.859 | 1.5 | 1.77279 / 49.5 | element 5 |
| 11 | -35.639 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | -4.758 | -3.302E-06 | -2.866E-09 | -1.307E-10 |
| 2 | -0.5681 | -1.997E-06 | -1.194E-08 | 8.592E-11 |
| 8 | -8.425 | 6.561E-07 | -1.741E-09 | 1.857E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
