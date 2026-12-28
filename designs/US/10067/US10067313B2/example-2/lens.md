# Miniature camera lens, 7 elements, 3.37 mm, f/2.2

- lens: US10067313B2/example-2
- source: US10067313B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 1 | 1.687 | 0.36 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.08 | 0.081 | air | stop, asphere |
| 3 | 2.069 | 0.627 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.335 | 0.012 | air | asphere |
| 5 | -12.711 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.963 | 0.337 | air | asphere |
| 7 | -1.851 | 0.511 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.255 | 0.036 | air | asphere |
| 9 | 14.291 | 0.415 | 1.6355 / 24 | element 5, asphere |
| 10 | 11.555 | 0.06 | air | asphere |
| 11 | 5.14 | 0.303 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.728 | 0.151 | air | asphere |
| 13 | -9.215 | 0.292 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.376 | 0.14 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.035E-01 | 1.546E-01 | -6.963E-01 | 8.976E-01 | -4.726E-01 | -1.734E-01 | 2.316E-01 |
| 2 | 0 | -2.43E-01 | 3.61E-01 | -3.129E+00 | 7.06E+00 | -4.768E+00 | -2.712E+00 | 3.926E+00 |
| 3 | 0 | -1.037E-01 | -2.199E-01 | -6.181E-01 | 1.739E+00 | -6.029E-01 | -5.764E-01 | 4.109E-01 |
| 4 | 0 | -1.993E-01 | 1.142E-02 | 4.385E-02 | 5.225E-01 | -7.827E-01 | 1.273E-02 | 4.693E-01 |
| 5 | 0 | -2.463E-01 | -5.153E-01 | 1.901E+00 | -2.25E+00 | 7.89E-01 | 7.249E-01 | -4.881E-01 |
| 6 | 0 | -9.455E-03 | -4.924E-01 | 1.27E+00 | -1.695E+00 | 8.868E-01 | 9.271E-02 | -1.255E-01 |
| 7 | 0 | 2.488E-01 | -9.798E-02 | 1.387E-01 | -5.087E-02 | -4.688E-01 | 4.874E-01 | -1.679E-01 |
| 8 | 0 | 1.703E-01 | 6.899E-02 | 1.171E-01 | -6.243E-02 | -1.388E-02 | -3.738E-03 | 7.153E-03 |
| 9 | 0 | -1.639E-01 | 1.073E-01 | -8.969E-02 | 9.542E-03 | -4.894E-03 | -4.582E-03 | 4.992E-03 |
| 10 | 0 | -1.5E-01 | 5.422E-02 | -2.166E-02 | -9.624E-03 | 1.901E-03 | 7.129E-04 | 6.232E-04 |
| 11 | 0 | -2.03E-01 | 2.297E-03 | 2.201E-02 | 2.78E-04 | 6.385E-04 | -7.657E-05 | -2.699E-04 |
| 12 | 0 | -1.577E-01 | 2.996E-02 | 2.442E-03 | -2.418E-03 | -2.139E-04 | 1.344E-04 | 1.979E-05 |
| 13 | 0 | -9.538E-02 | 9.84E-02 | -4.715E-02 | 1.099E-02 | -3.581E-03 | 1.355E-03 | -1.798E-04 |
| 14 | 0 | -2.024E-01 | 1.307E-01 | -6.82E-02 | 2.474E-02 | -5.882E-03 | 7.922E-04 | -4.563E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
