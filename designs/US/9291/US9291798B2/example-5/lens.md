# Miniature camera lens, 6 elements, 6.916 mm, f/2.4

- lens: US9291798B2/example-5
- source: US9291798B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.916
- f_number: 2.4
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.916 mm at f/2.4, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 4.041 | 1.047 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -11.886 | 0.157 | air | asphere |
| 4 | 12.813 | 0.45 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 3.618 | 0.537 | air | asphere |
| 6 | 11.71 | 0.805 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -29.145 | 0.598 | air | asphere |
| 8 | -3.161 | 1.201 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -1.991 | 0.045 | air | asphere |
| 10 | 10.872 | 0.8 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 5.134 | 0.552 | air | asphere |
| 12 | 7.25 | 1.322 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.811 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.474E-03 | -1.289E-03 | 1.559E-04 | -1.83E-04 | 0 | 0 | 0 |
| 3 | 0 | 6.458E-03 | -4.96E-03 | -3.592E-04 | 9.662E-05 | 0 | 0 | 0 |
| 4 | 0 | -5.685E-04 | 1.067E-03 | -2.297E-03 | 4.656E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.33E-02 | 5.792E-03 | -1.964E-03 | 2.553E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.392E-02 | 1.054E-03 | -3.285E-04 | 1.262E-04 | 0 | 0 | 0 |
| 7 | 0 | -8.317E-03 | -1.239E-04 | -1.186E-04 | 7.792E-05 | 0 | 0 | 0 |
| 8 | 0 | 1.987E-03 | 3.203E-03 | 3.133E-06 | -1.964E-05 | 0 | 0 | 0 |
| 9 | -2.512 | -1.044E-02 | 1.924E-03 | 6.566E-05 | -1.041E-05 | -2.908E-07 | -1.083E-08 | 0 |
| 10 | 0 | 1.701E-04 | -9.337E-04 | 5.271E-05 | -3.837E-06 | 1.69E-07 | 0 | 0 |
| 11 | 0 | -7.304E-03 | -6.145E-05 | 4.496E-06 | -1.38E-07 | 2.687E-08 | -1.006E-09 | 0 |
| 12 | 0 | -1.291E-02 | 5.602E-04 | 6.196E-06 | -9.614E-07 | 1.342E-08 | 3.714E-10 | -8.245E-12 |
| 13 | -6.302 | -7.147E-03 | 4.007E-04 | -1.83E-05 | 5.187E-07 | -8.217E-09 | 7.249E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.916 | mm | 0.0277 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
