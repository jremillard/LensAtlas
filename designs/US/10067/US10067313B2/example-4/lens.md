# Miniature camera lens, 7 elements, 3.37 mm, f/2.2

- lens: US10067313B2/example-4
- source: US10067313B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.37 mm at f/2.2, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.74 | 0.353 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.078 | 0.074 | air | stop, asphere |
| 3 | 2.105 | 0.642 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.421 | 0.021 | air | asphere |
| 5 | -17.903 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.54 | 0.331 | air | asphere |
| 7 | -1.594 | 0.45 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.251 | 0.058 | air | asphere |
| 9 | 11.093 | 0.445 | 1.6355 / 24 | element 5, asphere |
| 10 | 6.053 | 0.07 | air | asphere |
| 11 | 4.217 | 0.319 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.806 | 0.129 | air | asphere |
| 13 | -25.224 | 0.292 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.369 | 0.14 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.059E-01 | 1.519E-01 | -6.957E-01 | 9.014E-01 | -4.692E-01 | -1.711E-01 | 2.338E-01 |
| 2 | 0 | -2.42E-01 | 3.601E-01 | -3.128E+00 | 7.058E+00 | -4.769E+00 | -2.705E+00 | 3.941E+00 |
| 3 | 0 | -1.054E-01 | -2.159E-01 | -6.197E-01 | 1.737E+00 | -5.978E-01 | -5.618E-01 | 4.096E-01 |
| 4 | 0 | -1.99E-01 | 1.66E-02 | 5.257E-02 | 5.262E-01 | -7.864E-01 | 7.137E-03 | 4.777E-01 |
| 5 | 0 | -2.303E-01 | -5.051E-01 | 1.902E+00 | -2.253E+00 | 7.865E-01 | 7.259E-01 | -4.857E-01 |
| 6 | 0 | -1.269E-02 | -4.889E-01 | 1.274E+00 | -1.695E+00 | 8.861E-01 | 8.995E-02 | -1.334E-01 |
| 7 | 0 | 2.686E-01 | -8.696E-02 | 1.475E-01 | -4.466E-02 | -4.663E-01 | 4.854E-01 | -1.752E-01 |
| 8 | 0 | 1.76E-01 | 7.701E-02 | 1.205E-01 | -6.102E-02 | -1.408E-02 | -5.581E-03 | 3.934E-03 |
| 9 | 0 | -1.778E-01 | 1.01E-01 | -9.084E-02 | 4.372E-03 | -1.141E-02 | -7.648E-03 | 8.843E-03 |
| 10 | 0 | -1.619E-01 | 4.96E-02 | -2.249E-02 | -9.49E-03 | 2.128E-03 | 8.518E-04 | 6.754E-04 |
| 11 | 0 | -2.12E-01 | 2.271E-03 | 2.202E-02 | 2.24E-04 | 6.022E-04 | -9.079E-05 | -2.71E-04 |
| 12 | 0 | -1.486E-01 | 2.966E-02 | 2.301E-03 | -2.471E-03 | -2.36E-04 | 1.248E-04 | 1.563E-05 |
| 13 | 0 | -1.016E-01 | 9.787E-02 | -4.729E-02 | 1.095E-02 | -3.587E-03 | 1.356E-03 | -1.785E-04 |
| 14 | 0 | -2.04E-01 | 1.305E-01 | -6.819E-02 | 2.475E-02 | -5.881E-03 | 7.921E-04 | -4.569E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
