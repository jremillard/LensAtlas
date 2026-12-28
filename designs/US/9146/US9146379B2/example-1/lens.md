# Miniature camera lens, 3 elements, 2.36 mm, f/2.5

- lens: US9146379B2/example-1
- source: US9146379B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.5
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.36 mm at f/2.5, with a half field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.061 | 0.411 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 2.805 | 0.207 | air | asphere |
| 3 | -20.713 | 0.235 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -8.296 | 0.369 | air | asphere |
| 5 | 2.028 | 0.819 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.697 | 0.1 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.569 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.203E-01 | 1.076E+00 | -3.66E+00 | -2.154E+01 | 8.856E+01 | 2.153E+02 | -9.584E+02 |
| 2 | 0 | -1.283E-01 | -1.004E+00 | 5.314E+00 | -2.064E+01 | -1.377E+01 | 1.811E+02 | -2.983E+02 |
| 3 | 0 | -8.391E-01 | 2.869E+00 | -1.517E+01 | 4.288E+01 | -2.87E+01 | -4.285E+01 | -2.568E+01 |
| 4 | 0 | -8.826E-01 | 2.64E+00 | -6.575E+00 | 1.181E+01 | 3.318E-01 | 8.196E+00 | -3.03E+01 |
| 5 | 0 | -6.562E-01 | 3.162E-01 | -1.967E-01 | -1.377E-01 | 3.307E-01 | 2.126E-03 | -8.356E-02 |
| 6 | 0 | -2.751E-01 | 5.633E-02 | 1.209E-02 | -1.403E-02 | -4.773E-03 | 5.395E-03 | -1.123E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.71 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -140.28 | mm | 1.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
