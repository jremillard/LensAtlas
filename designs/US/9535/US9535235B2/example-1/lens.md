# Miniature camera lens, 5 elements, 3.04 mm, f/2.3

- lens: US9535235B2/example-1
- source: US9535235B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.3
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 3.04 mm at f/2.3, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.388 | 0.449 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.46 | 0.056 | air | asphere |
| 4 | -56.627 | 0.19 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.725 | 0.253 | air | asphere |
| 6 | infinity | 0.252 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.38 | air | asphere |
| 8 | -2.016 | 0.442 | 1.544 / 55.57 | element 3, asphere |
| 9 | -0.631 | 0.048 | air | asphere |
| 10 | 2.336 | 0.242 | 1.535 / 56.16 | element 4, asphere |
| 11 | 0.735 | 0.325 | air | asphere |
| 12 | -3.248 | 0.195 | 1.535 / 56.16 | element 5, asphere |
| 13 | 9.95 | 0.15 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3857 | -4.944E-02 | 4.052E-02 | -5.292E-01 | 5.449E-01 | 9.296E-01 | -2.958E+00 |
| 3 | 0 | -3.279E-01 | 2.024E+00 | -7.987E+00 | 1.797E+01 | -2.561E+01 | 1.557E+01 |
| 4 | 0 | -5.177E-01 | 3.585E+00 | -1.215E+01 | 2.447E+01 | -3.265E+01 | 2.091E+01 |
| 5 | -30.85 | -1.417E-01 | 1.58E+00 | -4.142E+00 | 6.154E+00 | -6.943E+00 | 4.411E+00 |
| 6 | 0 | -3.976E-01 | 4.556E-01 | -4.49E-01 | 1.201E+00 | -8.413E-01 | 0 |
| 7 | 0 | -2.019E-01 | 1.289E-01 | -2.38E-01 | 4.938E-01 | 0 | 0 |
| 8 | 0 | 1.042E-01 | -3.501E-03 | -2.671E-02 | -1.099E-01 | 9.101E-02 | 0 |
| 9 | -4.361 | -2.426E-01 | 3.38E-01 | -1.661E-01 | 9.53E-02 | -6.183E-02 | 1.46E-02 |
| 10 | 0 | -2.952E-01 | 6.848E-02 | 1.828E-02 | -1.382E-02 | 2.829E-03 | -1.955E-04 |
| 11 | -8.87 | -1.978E-01 | 9.697E-02 | -4.198E-02 | 1.385E-02 | -2.88E-03 | 2.569E-04 |
| 12 | 0 | 5.181E-02 | -1.765E-03 | -3.292E-04 | -7.781E-05 | 0 | 0 |
| 13 | 0 | -2.83E-02 | 5.885E-03 | 3.45E-04 | -2.434E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.83 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
