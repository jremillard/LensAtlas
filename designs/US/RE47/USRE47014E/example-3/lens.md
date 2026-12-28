# Miniature camera lens, 5 elements, 4.766 mm, f/2.9

- lens: USRE47014E/example-3
- source: USRE47014E
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.766
- f_number: 2.9
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic INC from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.766 mm at f/2.9, with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.315 | 0.56 | 1.535 / 56.2 | element 1, asphere |
| 3 | -5.667 | 0.156 | air | asphere |
| 4 | 14.2 | 0.295 | 1.634 / 23.9 | element 2, asphere |
| 5 | 2.35 | 0.485 | air | asphere |
| 6 | 7.54 | 0.428 | 1.5434 / 56 | element 3, asphere |
| 7 | 98.257 | 0.446 | air | asphere |
| 8 | -1.386 | 0.652 | 1.5434 / 56 | element 4, asphere |
| 9 | -1.005 | 0.1 | air | asphere |
| 10 | 5.111 | 0.882 | 1.535 / 56.2 | element 5, asphere |
| 11 | 1.478 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 13 | infinity | 0.84091 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.0609735E-02 | -8.663575E-03 | -4.1092465E-02 | 1.4610217E-02 | 0 | 0 | 0 |
| 3 | 0 | 2.9740191E-02 | -5.877775E-02 | -2.2460108E-02 | 2.5927431E-02 | 0 | 0 | 0 |
| 4 | 0 | 5.7597969E-02 | -3.2080574E-02 | -8.306418E-03 | 2.65503E-02 | 0 | 0 | 0 |
| 5 | 0 | 3.7999286E-03 | 2.0353948E-02 | -9.8598681E-03 | 1.0758619E-02 | 0 | 0 | 0 |
| 6 | 0 | -6.3793469E-02 | 5.5178545E-03 | -6.41788E-03 | 8.1174025E-03 | 0 | 0 | 0 |
| 7 | 0 | -3.1834097E-02 | -4.8702563E-03 | -2.5983774E-03 | 2.0212526E-03 | 0 | 0 | 0 |
| 8 | -0.4619444 | 6.9350049E-02 | -5.1916822E-03 | 1.8682594E-02 | -8.942917E-03 | 1.3942614E-03 | 0 | 0 |
| 9 | -1.013112 | 8.1085778E-02 | -4.1721302E-02 | 2.3744754E-02 | -3.800429E-03 | 7.4937061E-05 | 0 | 0 |
| 10 | -82.92241 | -2.6011142E-02 | -7.7102124E-03 | 6.1622809E-03 | -1.5640982E-03 | 1.3063488E-05 | 5.5529881E-05 | -6.29965E-06 |
| 11 | -8.246814 | -4.5770587E-02 | 1.2151448E-02 | -3.1734309E-03 | 6.1093272E-04 | -8.7817174E-05 | 7.8389771E-06 | -3.1638966E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.766 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
