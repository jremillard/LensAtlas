# Miniature camera lens, 6 elements, 5.25 mm, f/2.4

- lens: US9804359B2/example-4
- source: US9804359B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.25
- f_number: 2.4
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.25 mm at f/2.4, with a half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.803 | 0.603 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 68.05 | 0.035 | air | asphere |
| 3 | 14.055 | 0.239 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.132 | 0.365 | air | asphere |
| 5 | 3.353 | 0.276 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 3.065 | 0.066 | air | asphere |
| 7 | 22.643 | 1.457 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.192 | 0.407 | air | asphere |
| 9 | -102.11 | 0.918 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 51.413 | 0.227 | air | asphere |
| 11 | -5.045 | 0.598 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 4.252 | 0.14 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.51E-03 | 1.569E-02 | -2.478E-02 | 1.018E-02 | 7.283E-03 | -5.553E-03 | -7.502E-04 |
| 2 | 0 | 1.956E-01 | -4.863E-01 | 5.796E-01 | -3.685E-01 | 1.009E-01 | 2.645E-03 | -6.085E-03 |
| 3 | 0 | 2.044E-01 | -5.045E-01 | 6.015E-01 | -3.343E-01 | 4.369E-02 | 3.047E-02 | -8.225E-03 |
| 4 | 0 | 5.406E-02 | -1.035E-01 | 1.506E-01 | -6.187E-02 | -4.653E-03 | 4.647E-03 | 3.855E-03 |
| 5 | 0 | -1.078E-01 | -5.276E-02 | 5.994E-02 | -5.894E-02 | 5.489E-02 | -4.051E-02 | 1.299E-02 |
| 6 | 0 | -9.474E-02 | -1.903E-02 | -9.105E-04 | 1.656E-02 | -1.3E-02 | 1.987E-03 | 1.594E-03 |
| 7 | 0 | 3.512E-03 | 2.295E-02 | -2.536E-02 | 1.002E-02 | -2.174E-04 | 3.246E-04 | -2.636E-04 |
| 8 | 0 | -3.967E-02 | 3.052E-02 | -1.543E-02 | 6.986E-03 | -4.283E-04 | -6.357E-04 | 1.352E-04 |
| 9 | 0 | -8.058E-02 | 6.933E-03 | -8.491E-03 | 9.376E-04 | 1.056E-03 | -4.552E-04 | 6.504E-05 |
| 10 | 0 | -4.023E-03 | -1.187E-02 | 1.613E-03 | 2.357E-05 | 4.827E-07 | -6.75E-09 | -1.476E-07 |
| 11 | 0 | -1.169E-02 | 1.625E-03 | 5.718E-05 | 7.718E-06 | -3.251E-06 | 1.582E-07 | -1.603E-09 |
| 12 | 0 | -5.721E-02 | 1.191E-02 | -1.294E-03 | 5.632E-05 | -4.273E-07 | 3.294E-08 | -5.101E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.25 | mm | 0.021 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.453 | mm | 0.0276 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.396 | mm | 0.0512 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -100.229 | mm | 0.802 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.744 | mm | 0.054 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -53.684 | mm | 0.429 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.222 | mm | 0.0338 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
