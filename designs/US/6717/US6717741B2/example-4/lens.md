# Zoom lens, 6 elements, 39.77 to 121 mm, f/5.35 to 13.4

- lens: US6717741B2/example-4
- source: US6717741B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.77 to 121
- f_number: 5.35 to 13.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 8 aspheric
surfaces. The focal length is 39.77 to 121 mm at f/5.35 to 13.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.77 | 5.348 | not given | 10.1389 | 9.070333 |
| 2 | 75.17 | 9.014 | not given | 3.6929 | 38.842544 |
| 3 | 121 | 13.401 | not given | 0.95 | 77.386519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.8065 | 0.6186 | 1.788 / 47.37 | element 1, asphere |
| 2 | -33.997 | 0.2 | air | asphere |
| 3 | 12.4545 | 2.9529 | 1.497 / 81.54 | element 2, asphere |
| 4 | -15.8967 | 3.1244 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 33.085 | 0.6424 | 1.48749 / 70.23 | element 3 |
| 7 | 91.9667 | d7 | air | asphere |
| 8 | -22.9955 | 0.6201 | 1.7859 / 44.2 | element 4, asphere |
| 9 | -42.3545 | 0.5762 | air |  |
| 10 | -849.0712 | 3.6 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -36.0139 | 4.0019 | air | asphere |
| 12 | -8.906 | 2.6533 | 1.7725 / 49.6 | element 6, asphere |
| 13 | -26.385 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5187E-05 | 6.8236E-07 | -4.4159E-09 | 7.2364E-10 |
| 2 | 0 | 2.5035E-05 | 8.3581E-07 | 1.2126E-08 | 4.4769E-10 |
| 3 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | 2.6402E-04 | 1.4483E-06 | -1.0587E-08 | 1.4041E-09 |
| 8 | 0 | 6.01E-04 | -1.1632E-05 | 1.0772E-07 | 1.4071E-10 |
| 10 | -131300 | -7.0245E-04 | 1.0971E-05 | 2.2681E-08 | -1.5196E-09 |
| 11 | 0 | -2.4274E-04 | 9.5356E-07 | 7.4495E-08 | -8.2675E-10 |
| 12 | 0 | -2.2809E-05 | -3.0994E-07 | 4.2226E-08 | -7.9776E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.77 | mm | 0.159 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.071 | mm | 0.0363 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 75.17 | mm | 0.301 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.845 | mm | 0.155 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 121 | mm | 0.484 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.39 | mm | 0.31 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
