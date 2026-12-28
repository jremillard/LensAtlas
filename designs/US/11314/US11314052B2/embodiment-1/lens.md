# Miniature camera lens, 6 elements, 3.837 mm, f/2.02

- lens: US11314052B2/embodiment-1
- source: US11314052B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.837
- f_number: 2.02
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.837 mm at f/2.02, with a half field
of 40.05 degrees.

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
- Half field: 40.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 7.582 | 0.217 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 9.279 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.568 | 0.575 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | 31.329 | 0.04 | air | 4 in the patent, asphere |
| 6 | 20.761 | 0.22 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.343 | 0.385 | air | 6 in the patent, asphere |
| 8 | 6.269 | 0.27 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.642 | 0.422 | air | 8 in the patent, asphere |
| 10 | -5.195 | 0.587 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.023 | 0.299 | air | 10 in the patent, asphere |
| 12 | -2.67 | 0.375 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.64 | 0.871 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.8327E-02 | 3.4754E-02 | -4.8515E-03 | 4.1934E-03 | -3.0006E-04 | 1.7133E-03 | -1.515E-03 |
| 3 | 0 | -2.0102E-02 | 2.3697E-02 | 3.6574E-02 | -1.708E-02 | 1.6353E-03 | -4.5547E-04 | 2.756E-03 |
| 4 | -0.36099 | 2.7353E-02 | -2.7433E-02 | 3.4515E-02 | -2.8796E-02 | -2.4427E-02 | 3.2537E-02 | -6.1599E-02 |
| 5 | 0 | -1.0656E-01 | 1.2514E-01 | -1.9155E-01 | 2.1389E-02 | 5.5079E-02 | -2.4917E-03 | -2.6601E-02 |
| 6 | -50 | -6.1413E-02 | 2.162E-01 | -2.0025E-01 | -2.4456E-02 | 6.0831E-02 | 1.3166E-01 | -6.9649E-02 |
| 7 | -0.086971 | 3.7397E-02 | 9.0204E-02 | 5.5882E-02 | -7.1365E-02 | -1.7375E-01 | 2.9323E-01 | -1.0599E-02 |
| 8 | 0 | -1.2711E-01 | 1.0136E-02 | 2.4797E-02 | -2.2659E-02 | 1.1796E-02 | 1.9216E-02 | -3.3676E-02 |
| 9 | 0 | -1.1096E-01 | 2.8383E-02 | -2.8704E-02 | 2.7209E-02 | 2.6689E-03 | -2.2497E-04 | -2.7871E-03 |
| 10 | 5.6225 | -8.6763E-03 | -2.8879E-02 | 3.972E-02 | -4.553E-02 | 1.75E-02 | -8.6878E-04 | -2.9193E-04 |
| 11 | -4.0096 | -4.9975E-02 | 2.6484E-02 | 1.3589E-02 | -1.2169E-02 | 1.807E-03 | 3.031E-04 | -8.4818E-05 |
| 12 | -29.394 | -1.0105E-01 | 4.1306E-02 | -7.5398E-03 | 6.8221E-04 | -6.423E-06 | -3.3028E-06 | 1.4445E-07 |
| 13 | -12.354 | -6.7418E-02 | 2.2905E-02 | -6.2298E-03 | 8.2654E-04 | -2.2681E-05 | -7.9642E-06 | 8.0397E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.837 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.05 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
