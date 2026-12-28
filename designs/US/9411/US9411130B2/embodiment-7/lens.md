# Miniature camera lens, 6 elements, 7.487 mm, f/1.87

- lens: US9411130B2/embodiment-7
- source: US9411130B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.487
- f_number: 1.87
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.487 mm at
f/1.87, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.142 | 1.23 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -7.09 | 0.1 | air | asphere |
| 3 | infinity | 0.096 | air | stop |
| 4 | 5.075 | 0.79 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.422 | 0.717 | air | asphere |
| 6 | 20.211 | 0.88 | 1.53113 / 55.75 | element 3, asphere |
| 7 | -33.725 | 0.15 | air | asphere |
| 8 | 11.091 | 0.59 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 11.078 | 0.709 | air | asphere |
| 10 | -35.467 | 1.25 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.98 | 0.348 | air | asphere |
| 12 | -8.46 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 2.153 | 0.56 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.881E-03 | -9.539E-04 | 7.813E-05 | -1.952E-05 | 0 |
| 2 | 0 | 1.624E-03 | 2.548E-04 | -2.875E-04 | 2.044E-05 | 0 |
| 4 | 0 | -1.179E-02 | 5.452E-03 | -1.029E-03 | 8.013E-05 | 0 |
| 5 | 0 | -2.911E-02 | 6.343E-03 | -1.146E-03 | 5.777E-05 | 0 |
| 6 | 0 | -1.197E-03 | -3.133E-04 | 5.696E-05 | 4.371E-05 | 0 |
| 7 | 0 | -1.278E-02 | 6.894E-04 | -9.357E-05 | 3.253E-05 | 0 |
| 8 | 0 | -2.583E-02 | 8.841E-04 | 5.451E-04 | -5.395E-05 | 0 |
| 9 | 0 | -2.217E-02 | 1.304E-03 | 1.998E-04 | -8.668E-06 | 0 |
| 10 | 0 | -1.085E-02 | 8.879E-04 | -6.95E-05 | 2.989E-06 | 0 |
| 11 | -5.707 | -1.022E-02 | 2.995E-03 | -2.205E-04 | 4.113E-06 | 0 |
| 12 | 1.89 | -9.593E-03 | 1.895E-03 | -1.026E-04 | 1.916E-06 | 0 |
| 13 | -9.819 | -1.151E-02 | 1.127E-03 | -8.205E-05 | 3.042E-06 | -4.73E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.487 | mm | 0.0299 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
