# Zoom lens, 8 elements, 31.31 to 147.44 mm, f/4.6 to 13.15

- lens: US6091901A/example-10
- source: US6091901A
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.31 to 147.44
- f_number: 4.6 to 13.15
- half_field_deg: 28.85 to 6.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.31 to 147.44 mm at f/4.6 to 13.15, with a half field of 28.85 to 6.65 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 31.31 | 4.6 | 28.85 | 2.71 | 3 | 15.37 | 6.003612 |
| 2 | 147.44 | 13.15 | 6.65 | 29.31 | 16.18 | 2.19 | 64.504298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.142 | 1.2 | 1.6968 / 29.5 | element 1 |
| 2 | 21.156 | 0.58 | air |  |
| 3 | 21.484 | 2.91 | 1.62868 / 58.6 | element 2 |
| 4 | -452.874 | d4 | air |  |
| 5 | -87.738 | 1 | 1.87844 / 41.1 | element 3 |
| 6 | 30.234 | 2.11 | 1.847 / 23.8 | element 4 |
| 7 | 998.04 | 0.2 | air |  |
| 8 | 19.278 | 2.01 | 1.7204 / 43.5 | element 5 |
| 9 | 113.181 | 0.62 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -41.818 | 1 | 1.85805 / 27.7 | element 6, asphere |
| 12 | 50.303 | 1.1 | air |  |
| 13 | 38.884 | 7.27 | 1.487 / 70.4 | element 7 |
| 14 | -9.963 | d14 | air | asphere |
| 15 | -13.434 | 1.75 | 1.697 / 55.5 | element 8 |
| 16 | 122.667 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 6.7485 | -1.1049E-04 | -2.4484E-06 | 1.1253E-07 | -2.9118E-09 |
| 14 | 0 | 5.9814E-05 | -1.6442E-08 | 2.2143E-09 | 7.2657E-11 |
| 16 | 0 | -6.3878E-05 | 2.0627E-07 | -8.3079E-10 | 1.1561E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.31 | mm | 0.125 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 147.44 | mm | 0.59 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
