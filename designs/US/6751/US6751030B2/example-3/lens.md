# Zoom lens, 10 elements, 7.45 to 37 mm, f/2.8

- lens: US6751030B2/example-3
- source: US6751030B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.45 to 37
- f_number: 2.8
- half_field_deg: 32.7 to 8.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-taking apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 7.45 to 37 mm at f/2.8, with a half field
of 32.7 to 8.3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.45 | 2.8 | 32.7 | 2 | 30 | 3.62 | 3.04 | 2.012249 |
| 2 | 16.61 | 2.8 | not given | 11.42 | 10.07 | 6.8 | 6.02 | 2.051744 |
| 3 | 37 | 2.8 | 8.305 | 23.2 | 1.8 | 19.61 | 6.39 | 2.0007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.174 | 5.5 | 1.51633 / 64.2 | element 1 |
| 2 | -2716.614 | d2 | air |  |
| 3 | 50.435 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 10.608 | 4.7 | air |  |
| 5 | 198.546 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 16.816 | 1.7 | air |  |
| 7 | 15.988 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 37.416 | d8 | air |  |
| 9 | infinity | 2.3 | air | stop |
| 10 | 9.853 | 2.8 | 1.7433 / 49.3 | element 5, asphere |
| 11 | -422.142 | 0.3 | air |  |
| 12 | 11.114 | 2.4 | 1.6968 / 55.5 | element 6 |
| 13 | 38.099 | 0.7 | 1.84666 / 23.9 | element 7 |
| 14 | 6.158 | 2 | air |  |
| 15 | 254.815 | 1.4 | 1.60311 / 60.7 | element 8 |
| 16 | -146.162 | d16 | air |  |
| 17 | 16.773 | 3.4 | 1.73077 / 40.5 | element 9, asphere |
| 18 | -25.584 | 0.7 | 1.6968 / 55.5 | element 10 |
| 19 | 96.538 | d19 | air |  |
| 20 | infinity | 4 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.505 | 2.312E-04 | -1.947E-06 | 4.993E-08 | -1.152E-09 |
| 17 | 0.8657 | -3.579E-05 | 1.114E-07 | -1.522E-09 | 2.917E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.45 | mm | 0.0298 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.61 | mm | 0.0664 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 37 | mm | 0.148 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
