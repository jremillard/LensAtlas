# Miniature camera lens, 4 elements, 2.596 mm, f/2.05

- lens: US10649177B2/embodiment-1
- source: US10649177B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.596
- f_number: 2.05
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
lens". It has 4 elements and 8 aspheric surfaces. The focal length is 2.596 mm at f/2.05, with a
half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.08768 | 0.491 | 1.544 / 56 | 1 in the patent, element 1, asphere |
| 3 | -4.95472 | 0.048 | air | 2 in the patent, asphere |
| 4 | -9.372 | 0.25 | 1.661 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.16985 | 0.4 | air | 4 in the patent, asphere |
| 6 | -1.70699 | 0.633 | 1.544 / 56 | 5 in the patent, element 3, asphere |
| 7 | -0.74546 | 0.093 | air | 6 in the patent, asphere |
| 8 | 8.83076 | 0.364 | 1.535 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.81025 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | 9 in the patent |
| 11 | infinity | 0.366 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.365 | -7.89E-02 | -2.19E-01 | 7.16E-01 | -6.85E+00 | 2.22E+01 | -4.25E+01 | 2.93E+01 |
| 3 | -145 | 2.95E-02 | -1.31E+00 | 4.65E+00 | -1.56E+01 | 3.07E+01 | -3.3E+01 | 1.56E+01 |
| 4 | 11.9 | 4.23E-01 | -1.39E+00 | 4.24E+00 | -2.06E+01 | 9.46E+01 | -2.18E+02 | 1.91E+02 |
| 5 | -18.2 | 7.07E-01 | -6.72E+00 | 7.41E+01 | -4.6E+02 | 1.61E+03 | -2.98E+03 | 2.25E+03 |
| 6 | -39.1 | -8.96E-01 | 1.88E+00 | -5.24E+00 | 1.25E+01 | -3.09E+01 | 6.27E+01 | -6.87E+01 |
| 7 | -2.93 | -8.29E-02 | -2.19E+00 | 1.16E+01 | -2.98E+01 | 4.26E+01 | -3.12E+01 | 9.1E+00 |
| 8 | -2200 | -6.82E-01 | 1.02E+00 | -8.44E-01 | 4.95E-01 | -1.99E-01 | 4.59E-02 | -4.27E-03 |
| 9 | -7.15 | -3.75E-01 | 4.24E-01 | -3.48E-01 | 1.78E-01 | -5.61E-02 | 9.88E-03 | -7.17E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.596 | mm | 0.0104 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.688 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.553 | mm | 0.0284 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.975 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.694 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.4 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
