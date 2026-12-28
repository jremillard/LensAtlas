# Wide-angle lens, 6 elements, 1.024 mm, f/1.65

- lens: US10606028B2/embodiment-7
- source: US10606028B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.024
- f_number: 1.65
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.024 mm at f/1.65, with a half
field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.382532 | 0.41682 | 1.535218 / 56.11525 | element 1, asphere |
| 2 | 0.684509 | 1.210751 | air | asphere |
| 3 | 3.903262 | 1.228225 | 1.631979 / 21.5 | element 2, asphere |
| 4 | -95.504 | 0.18317 | air | asphere |
| 5 | infinity | -0.00764 | air | stop |
| 6 | 1.396343 | 0.628157 | 1.535218 / 56.11525 | element 3, asphere |
| 7 | -1.64536 | 0.154811 | air | asphere |
| 8 | -3.02744 | 0.157977 | 1.631979 / 21.5 | element 4, asphere |
| 9 | 1.984331 | 0.097671 | air | asphere |
| 10 | 2.131563 | 0.615591 | 1.690034 / 52.75338 | element 5, asphere |
| 11 | -2.06191 | 0.094703 | air | asphere |
| 12 | -6.48919 | 0.45598 | 1.631979 / 21.5 | element 6, asphere |
| 13 | 19.07593 | 0.473093 | air | asphere |
| 14 | infinity | 0.21 | 1.523303 / 54.5172 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -9.73244 | 2.402933E-03 | -1.379539E-03 | 2.07547E-04 |
| 2 | -0.85349 | 6.3876555E-02 | 3.571116E-02 | -2.0684E-04 |
| 3 | 4.867885 | -4.1567994E-02 | 1.5002997E-02 | -1.4550848E-02 |
| 4 | 6038.831 | -9.88572E-02 | 2.0202594E-01 | -3.0430681E-02 |
| 6 | -2.10098 | -5.3413827E-02 | 1.5023631E-01 | -7.1715882E-02 |
| 7 | -0.47893 | 8.943646E-03 | -2.6592563E-02 | -2.0483234E-02 |
| 8 | -24.0194 | -4.2282039E-02 | -4.2249813E-02 | -1.5725082E-01 |
| 9 | -6.73803 | 1.6119583E-01 | -1.6968794E-01 | 6.3545486E-02 |
| 10 | -1.28606 | -2.1737343E-02 | 3.4506867E-02 | -7.0480461E-02 |
| 11 | 2.087706 | 2.5772038E-02 | 6.5052418E-02 | -4.7837613E-02 |
| 12 | -34.4335 | -2.4872652E-01 | 1.3127349E-01 | -3.5182558E-02 |
| 13 | 245.3055 | -9.1271187E-02 | 1.0886297E-01 | -2.167017E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0244 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
