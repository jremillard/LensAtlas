# Miniature camera lens, 5 elements, 4.088 mm, f/2.4

- lens: US8917457B2/example-8
- source: US8917457B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.088
- f_number: 2.4
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.088 mm at f/2.4, with a half field of 35.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.803 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.78 | 0.496 | 1.5447 / 56.15 | element 1, asphere |
| 2 | 41.952 | 0.025 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | 2.634 | 0.239 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.407 | 0.681 | air | asphere |
| 6 | 2.215 | 0.255 | 1.5447 / 56.15 | element 3, asphere |
| 7 | 2.413 | 0.519 | air | asphere |
| 8 | -5.003 | 0.603 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.736 | 0.25 | air | asphere |
| 10 | 1.435 | 0.474 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 0.859 | 0.888 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.70481 | -1.3313E-02 | -8.4362E-03 | 1.7965E-03 | -1.4921E-03 | 0 | 0 | 0 |
| 2 | -50 | -4.4141E-02 | 1.7111E-01 | -2.1221E-01 | 1.0379E-01 | 0 | 0 | 0 |
| 4 | -24.613 | -3.786E-02 | 1.7738E-01 | -2.1447E-01 | 9.2606E-02 | 2.1759E-03 | 0 | 0 |
| 5 | -6.1916 | 7.0933E-02 | 4.9933E-02 | -3.2122E-02 | -4.2435E-02 | 4.862E-02 | 0 | 0 |
| 6 | -8.6217 | -4.4078E-03 | -1.2443E-02 | 1.3738E-02 | -4.9632E-03 | 3.7169E-04 | 0 | 0 |
| 7 | -9.2416 | -4.8397E-03 | -1.524E-02 | 9.0521E-03 | -1.5714E-03 | -1.0856E-04 | 0 | 0 |
| 8 | -200 | -4.4631E-02 | 2.7562E-02 | -1.1795E-02 | 2.4813E-03 | -8.0763E-05 | 0 | 0 |
| 9 | -3.6661 | -6.8754E-02 | 4.3819E-02 | -1.874E-02 | 1.0075E-02 | -2.5813E-03 | 2.9099E-05 | 5.313E-05 |
| 10 | -11.587 | -1.717E-01 | 6.9062E-02 | -1.1737E-02 | 3.5704E-04 | 1.2705E-04 | -1.0704E-05 | 0 |
| 11 | -4.585 | -9.9485E-02 | 3.6976E-02 | -1.0091E-02 | 1.8092E-03 | -1.953E-04 | 9.3741E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.088 | mm | 0.0164 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.276 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.803 deg | 3.006 | mm | 0.0601 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
