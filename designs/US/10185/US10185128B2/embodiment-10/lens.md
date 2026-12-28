# Miniature camera lens, 5 elements, 1.69 mm, f/2.05

- lens: US10185128B2/embodiment-10
- source: US10185128B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.69
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 1.69 mm at f/2.05, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.986 | 0.426 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.955 | -0.036 | air | asphere |
| 3 | infinity | 0.086 | air | stop |
| 4 | 1.701 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.284 | 0.14 | air | asphere |
| 6 | 2.7 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.413 | 0.055 | air | asphere |
| 8 | 8.61 | 0.665 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.416 | 0.05 | air | asphere |
| 10 | 1.385 | 0.222 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.348 | 0.39 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.1685 | -4.0852E-02 | -4.9555E-01 | 1.5281E+00 | -3.45E+00 | -8.0041E+00 | 7.6949E-01 |
| 2 | 12.919 | -8.1076E-01 | 3.799E+00 | -2.0649E+01 | 4.2573E+01 | -1.4866E+01 | 1.2164E+01 |
| 4 | -16.063 | -9.4632E-01 | 2.8212E-01 | -2.6343E+00 | -3.1236E+01 | 3.2184E+01 | -3.6777E+01 |
| 5 | -7.5198 | -4.963E-01 | -2.7259E+00 | 1.0865E+01 | -3.4113E+01 | 1.7883E+01 | -9.3253E+00 |
| 6 | 0 | -1.0047E+00 | 2.9896E-01 | 1.3807E+00 | 1.6193E+01 | -5.1062E+01 | 0 |
| 7 | 0 | -7.3244E-01 | 1.1922E+00 | -2.6686E+00 | 6.8624E+00 | -7.662E+00 | 0 |
| 8 | -39.045 | 2.9795E-01 | 8.098E-01 | -3.7155E+00 | 6.4838E+00 | -3.9597E+00 | -4.7878E-01 |
| 9 | -3.754 | -6.77E-01 | 1.3369E+00 | -1.1972E+00 | 4.3702E+00 | -4.0503E+00 | 0 |
| 10 | 0 | -1.0909E+00 | 1.1736E+00 | -5.6327E-01 | -4.2485E-01 | 6.2189E-01 | -3.3483E-01 |
| 11 | -4.1571 | -5.2035E-01 | 6.3136E-01 | -5.1004E-01 | 1.7326E-01 | 1.2064E-02 | -2.3855E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.00676 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.34 | mm | 0.0827 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.97 | mm | 0.0398 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.75 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.92 | mm | 0.00736 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
