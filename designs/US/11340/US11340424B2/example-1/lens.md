# Miniature camera lens, 8 elements, f/1.9

- lens: US11340424B2/example-1
- source: US11340424B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.388
- f_number: 1.9
- half_field_deg: 39.655
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 14 aspheric surfaces. The focal length is 4.388 mm at f/1.9, with a
half field of 39.655 degrees.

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
- Half field: 39.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.795 | 0.706 | 1.546 / 56.11 | element 1, asphere |
| 2 | 7.026 | 0.154 | air | asphere |
| 3 | 14.528 | 0.23 | 1.677 / 19.24 | element 2, stop |
| 4 | 4.643 | 0.237 | air | asphere |
| 5 | 6.269 | 0.415 | 1.546 / 56.11 | element 3, asphere |
| 6 | 9.993 | 0.162 | air |  |
| 7 | 5.018 | 0.26 | 1.677 / 19.27 | element 4, asphere |
| 8 | 5.109 | 0.337 | air | asphere |
| 9 | -7.227 | 0.774 | 1.546 / 56.11 | element 5, asphere |
| 10 | -1.587 | 0.025 | air | asphere |
| 11 | -12.159 | 0.25 | 1.546 / 56.11 | element 6, asphere |
| 12 | -10.214 | 0.027 | air | asphere |
| 13 | -8.129 | 0.4 | 1.546 / 56.11 | element 7, asphere |
| 14 | -9.179 | 0.233 | air | asphere |
| 15 | -6.692 | 0.23 | 1.546 / 56.11 | element 8, asphere |
| 16 | 1.929 | 0.171 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.17 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.048 | 2.21E-02 | 1.11E-02 | -3.38E-02 | 9.34E-02 | -1.598E-01 | 1.654E-01 | -1.021E-01 | 3.4E-02 | -4.8E-03 |
| 2 | -0.8852 | -4.18E-02 | 5.86E-02 | -2.214E-01 | 5.998E-01 | -1.043E+00 | 1.1258E+00 | -7.342E-01 | 2.649E-01 | -4.06E-02 |
| 3 | -3.9564 | -9.63E-02 | 1.879E-01 | -5.654E-01 | 1.6233E+00 | -3.0298E+00 | 3.5408E+00 | -2.5024E+00 | 9.796E-01 | -1.63E-01 |
| 4 | -4.8667 | -6.83E-02 | 1.256E-01 | -2.315E-01 | 5.981E-01 | -1.1574E+00 | 1.4929E+00 | -1.1835E+00 | 5.215E-01 | -9.6E-02 |
| 5 | -6.0535 | -5.37E-02 | 6.41E-02 | -3.843E-01 | 1.076E+00 | -2.0031E+00 | 2.3634E+00 | -1.6902E+00 | 6.673E-01 | -1.104E-01 |
| 6 | -1.0507 | -1.016E-01 | 9.33E-02 | -2.23E-01 | 3.347E-01 | -4.324E-01 | 3.856E-01 | -2.085E-01 | 6.49E-02 | -9.8E-03 |
| 7 | 4.6044 | -2.324E-01 | 1.982E-01 | -6.013E-01 | 1.382E+00 | -2.0781E+00 | 1.9419E+00 | -1.0915E+00 | 3.428E-01 | -4.71E-02 |
| 8 | -8.7421 | -1.572E-01 | 9.82E-02 | -2.661E-01 | 5.435E-01 | -6.878E-01 | 5.413E-01 | -2.572E-01 | 6.73E-02 | -7.4E-03 |
| 9 | -27.3339 | -1.47E-02 | 2.37E-02 | -9.36E-02 | 1.181E-01 | -8.9E-02 | 4.66E-02 | -1.75E-02 | 4E-03 | -4E-04 |
| 10 | -1.3994 | 1.191E-01 | -1.718E-01 | 1.368E-01 | -7.64E-02 | 3.28E-02 | -9.6E-03 | 1.7E-03 | -2E-04 | 0 |
| 11 | -2.3975 | 5.34E-02 | -1.241E-01 | 9.39E-02 | -6.32E-02 | 3.02E-02 | -8.6E-03 | 1.4E-03 | -1E-04 | 0 |
| 12 | -0.2466 | -3.16E-02 | 4.69E-02 | -3.12E-02 | 1.09E-02 | -2.2E-03 | 2E-04 | 0 | 0 | 0 |
| 13 | -13.5145 | 2.62E-02 | -3.86E-02 | 2.62E-02 | -1.03E-02 | 2.4E-03 | -3E-04 | 0 | 0 | 0 |
| 14 | -50.6951 | 1.183E-01 | -1.302E-01 | 6.93E-02 | -2E-02 | 2.8E-03 | -1E-04 | 0 | 0 | 0 |
| 15 | -98.5085 | -7.83E-02 | -1.78E-02 | 6.31E-02 | -3.61E-02 | 1.02E-02 | -1.7E-03 | 2E-04 | 0 | 0 |
| 16 | -1.1776 | -2.027E-01 | 1.04E-01 | -3.71E-02 | 9.2E-03 | -1.6E-03 | 2E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.088 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 4.388 | mm | 0.0176 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.387 mm follows from the table.
