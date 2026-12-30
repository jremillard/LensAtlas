# Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 4.1

- lens: US7540671B2/example-7-lens-table-15
- source: US7540671B2
- example: Example 7 lens table 15, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 13.2
- f_number: 2.8 to 4.1
- half_field_deg: 33 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.4 to 13.2 mm at
f/2.8 to 4.1, with a half field of 33 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 33 | 0.25 | 5.38 | 1.16 | 0.3 | 3.87 | 0.728595 |
| 2 | 7.6 | 3.5 | 17.9 | 1.67 | 3.17 | 0.15 | 1.42 | 4.53 | 0.707354 |
| 3 | 13.2 | 4.1 | 10.5 | 2.81 | 0.15 | 0.1 | 2.02 | 5.87 | 0.722687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.875 | 1.22 | 1.497 / 81.54 | element 1, asphere |
| 2 | -11.898 | d2 | air |  |
| 3 | -6.694 | 0.6 | 1.816 / 46.62 | element 2, asphere |
| 4 | 4.386 | 0.38 | air |  |
| 5 | 5.629 | 0.78 | 1.84666 / 23.78 | element 3 |
| 6 | 15.581 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 2.89 | 2 | 1.72916 / 54.68 | element 4, asphere |
| 9 | -7.475 | 0.1 | air |  |
| 10 | -40.151 | 0.6 | 1.84666 / 23.78 | element 5 |
| 11 | 3.043 | d11 | air | asphere |
| 12 | 8.251 | 0.65 | 1.84666 / 23.78 | element 6, asphere |
| 13 | 110.712 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.859 | -2.87331E-04 | -1.36425E-05 | -2.10759E-07 | -2.46485E-05 |
| 3 | -6.859 | -6.46103E-04 | 6.43816E-05 | -2.35771E-06 | -2.46485E-05 |
| 8 | 0.202 | -4.23004E-03 | -5.62239E-04 | 1.16888E-05 | -2.46485E-05 |
| 11 | -0.93 | 1.38536E-02 | 1.6523E-03 | 1.4806E-04 | 0 |
| 12 | -4.825 | 1.27515E-03 | 1.2367E-04 | -2.14636E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 7 lens table 15 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 7 lens table 15 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | lens table of Example 7 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
