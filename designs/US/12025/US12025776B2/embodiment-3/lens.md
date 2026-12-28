# Miniature camera lens, 5 elements, 3.612 mm, f/2.05

- lens: US12025776B2/embodiment-3
- source: US12025776B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.612
- f_number: 2.05
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.612 mm at f/2.05, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.298 | air | stop in the patent, stop |
| 2 | 1.314 | 0.576 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 4.43 | 0.099 | air | 2 in the patent, asphere |
| 4 | 67.896 | 0.242 | 1.6504 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 5.778 | 0.401 | air | 4 in the patent, asphere |
| 6 | 2.779 | 0.3 | 1.6504 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 2.452 | 0.311 | air | 6 in the patent, asphere |
| 8 | -16.258 | 0.769 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -1.133 | 0.183 | air | 8 in the patent, asphere |
| 10 | -7.184 | 0.368 | 1.5348 / 56 | 9 in the patent, element 5, asphere |
| 11 | 1.204 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.289 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.27389 | -2.2167E-02 | 5.0543E-02 | -3.626E-01 | 1.1011E+00 | -1.9679E+00 | 1.8203E+00 | -7.3375E-01 |
| 3 | -81.223 | -1.1001E-02 | -9.4751E-02 | -8.1583E-02 | 1.3064E+00 | -3.3497E+00 | 3.4153E+00 | -1.305E+00 |
| 4 | -99 | -1.5406E-01 | 2.7382E-01 | -1.4778E-01 | 9.7069E-01 | -3.1923E+00 | 3.8684E+00 | -1.6168E+00 |
| 5 | 27.295 | -1.0155E-01 | 6.3679E-01 | -2.2061E+00 | 7.9328E+00 | -1.6168E+01 | 1.669E+01 | -6.6377E+00 |
| 6 | 5.7381 | -3.6906E-01 | 6.477E-01 | -2.2161E+00 | 4.797E+00 | -6.4845E+00 | 4.8353E+00 | -1.534E+00 |
| 7 | 2.5581 | -3.0773E-01 | 3.8169E-01 | -7.9511E-01 | 1.026E+00 | -8.6555E-01 | 4.2909E-01 | -9.0822E-02 |
| 8 | 2.7052 | -1.572E-03 | -1.3675E-01 | 3.8946E-01 | -5.1009E-01 | 3.1623E-01 | -9.0846E-02 | 9.7034E-03 |
| 9 | -4.6914 | -2.9719E-02 | -1.239E-01 | 2.665E-01 | -1.7824E-01 | 5.64E-02 | -8.6731E-03 | 5.1786E-04 |
| 10 | 3.9426 | -2.3561E-01 | 1.1843E-01 | 5.6695E-03 | -1.8651E-02 | 5.7133E-03 | -7.3017E-04 | 3.4672E-05 |
| 11 | -9.1047 | -1.4372E-01 | 9.0735E-02 | -4.5574E-02 | 1.5544E-02 | -3.3502E-03 | 3.9721E-04 | -1.9285E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.612 | mm | 0.0144 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
