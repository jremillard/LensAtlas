# Zoom lens, 7 elements, 39.107 to 101.658 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-8
- source: US5576891A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.107 to 101.658
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.107 to 101.658 mm at f/4.6 to 9.2, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.107 | 4.6 | 28.4 | 16.49 | 7.326921 |
| 2 | 63.076 | not given | not given | 7.85 | 31.993385 |
| 3 | 101.658 | 9.2 | 12 | 2.5 | 71.697616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.007 | 2.1 | 1.56732 / 42.84 | element 1 |
| 2 | 49.557 | 1.76 | air |  |
| 3 | -15.841 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 16.644 | 0.1 | air |  |
| 5 | 15.838 | 5 | 1.58913 / 61.25 | element 3 |
| 6 | -17.255 | 0.6 | air |  |
| 7 | 65.892 | 3.44 | 1.58313 / 59.46 | element 4 |
| 8 | -21.7 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -49.92 | 2.78 | 1.70154 / 41.15 | element 5 |
| 11 | -20.647 | 2.97 | air |  |
| 12 | -18.013 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -432.626 | 3.25 | air |  |
| 14 | -18.814 | 1.8 | 1.5168 / 64.2 | element 7 |
| 15 | -44.515 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.48075 | 6.55255E-06 | -7.08462E-08 | 3.17325E-09 | 1.96026E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.107 | mm | 0.156 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 101.658 | mm | 0.407 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 63.076 | mm | 0.252 | printed | lens table of Embodiment 8 in text.md, printed 63.176, see Notes |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 63.176. The trace gives 63.076, so one digit is wrong. The
  two other focal lengths agree to all digits.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
