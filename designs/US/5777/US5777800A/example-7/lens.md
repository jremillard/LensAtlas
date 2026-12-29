# Zoom lens, 5 elements, 39.2 to 130.8 mm, f/5.6 to 10.3

- lens: US5777800A/example-7
- source: US5777800A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 130.8
- f_number: 5.6 to 10.3
- half_field_deg: 28.35 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.2 to 130.8 mm at f/5.6 to 10.3, with a half field of 28.35 to 9.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.2 | 5.6 | 28.35 | 20 | 7.445993 |
| 2 | 71 | 7.6 | 16.75 | 9.97 | 36.096322 |
| 3 | 130.8 | 10.3 | 9.4 | 4.3 | 90.13672 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 78.15 | 1.2 | air |  |
| 3 | 21.126 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 20.389 | 3.68 | air | asphere |
| 5 | 344.712 | 6 | 1.51633 / 64.1 | element 3 |
| 6 | -13.266 | d6 | air |  |
| 7 | -85.276 | 4.5 | 1.497 / 56 | element 4, asphere |
| 8 | -21.488 | 3.51 | air | asphere |
| 9 | -11.432 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | -110.923 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.227565 | -1.26466E-04 | -2.36079E-06 | 1.98548E-09 | 0 | 0 |
| 4 | 0.612064 | -4.81361E-05 | -2.2637E-06 | 1.46456E-08 | 0 | 0 |
| 7 | 68.1003 | 3.58861E-05 | -6.83295E-08 | 1.69893E-08 | -2.48942E-10 | 1.18656E-12 |
| 8 | 0.262657 | -3.4592E-05 | -6.23553E-08 | 2.17873E-10 | 4.20139E-13 | -3.31265E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.1 | mm | 0.144 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 130.8 | mm | 0.523 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90 | mm | 0.36 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is on the image side of the first lens group and moves
  with it, but prints no distance.
