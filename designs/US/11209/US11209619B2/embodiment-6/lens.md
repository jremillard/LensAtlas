# Miniature camera lens, 3 elements, 2.295 mm, f/2.2

- lens: US11209619B2/embodiment-6
- source: US11209619B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.295
- f_number: 2.2
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.295 mm at f/2.2, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop in the patent, stop |
| 2 | 1.052 | 0.611 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 91.521 | 0.176 | air | 2 in the patent, asphere |
| 4 | -0.795 | 0.333 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.316 | 0.346 | air | 4 in the patent, asphere |
| 6 | 0.753 | 0.343 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 0.832 | 0.746 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.176 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -41.325 | 3.0633E+00 | -2.268E+01 | 1.0269E+02 | -1.2737E+02 | -9.4541E+02 | 4.163E+03 | -5.1254E+03 |
| 3 | 956.51 | -2.0468E+00 | 3.3345E+01 | -4.6814E+02 | 3.5831E+03 | -1.5712E+04 | 3.6938E+04 | -3.5983E+04 |
| 4 | -22.881 | -5.8428E+00 | 4.1439E+01 | -2.699E+02 | 1.3266E+03 | -4.4448E+03 | 1.0214E+04 | -1.2229E+04 |
| 5 | 0.64452 | -9.1174E-01 | -5.0463E-01 | 5.2621E+01 | -3.6372E+02 | 1.2942E+03 | -2.2721E+03 | 1.5489E+03 |
| 6 | -4.4191 | -5.0911E-01 | 3.2927E-01 | -1.1683E-02 | -2.3267E-02 | -5.7405E-02 | 4.4752E-02 | -8.6939E-03 |
| 7 | -0.86872 | -9.3602E-01 | 8.0503E-01 | -4.7687E-01 | 9.2224E-02 | 7.436E-02 | -5.1566E-02 | 9.3848E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.295 | mm | 0.00918 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.3 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
