# Zoom lens, 8 elements, 30.49 to 143.56 mm, f/4.6 to 13.15

- lens: US6091901A/example-7
- source: US6091901A
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 30.49 to 143.56
- f_number: 4.6 to 13.15
- half_field_deg: 29.5 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
30.49 to 143.56 mm at f/4.6 to 13.15, with a half field of 29.5 to 6.85 degrees. The table gives 2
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
| 1 | 30.49 | 4.6 | 29.5 | 1.91 | 3 | 15.27 | 5.989015 |
| 2 | 143.56 | 13.15 | 6.85 | 26.73 | 13.02 | 2 | 68.660974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -172.851 | 1.2 | 1.65867 / 32 | element 1 |
| 2 | 19.256 | 0.62 | air |  |
| 3 | 20.212 | 5 | 1.68122 / 56.1 | element 2 |
| 4 | -98.243 | d4 | air |  |
| 5 | -138.689 | 1 | 1.881 / 41 | element 3 |
| 6 | 28.984 | 1.83 | 1.847 / 23.8 | element 4 |
| 7 | 211.096 | 0.64 | air |  |
| 8 | 16.293 | 2.12 | 1.60613 / 36.9 | element 5 |
| 9 | 127.348 | 0.6 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -40.161 | 1 | 1.85149 / 25.2 | element 6, asphere |
| 12 | 46.937 | 2.15 | air |  |
| 13 | 49.843 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.724 | d14 | air | asphere |
| 15 | -13.556 | 1.75 | 1.67706 / 56.3 | element 8 |
| 16 | 110 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 11.738 | -1.3109E-04 | -1.999E-06 | 8.9861E-08 | -3.0803E-09 |
| 14 | 0 | 4.8874E-05 | 8.1531E-08 | -1.3529E-09 | 1.2217E-10 |
| 16 | 0 | -5.7629E-05 | 1.4892E-07 | -4.7057E-10 | 4.0782E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.49 | mm | 0.122 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 143.56 | mm | 0.574 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
