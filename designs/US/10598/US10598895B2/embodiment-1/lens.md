# Miniature camera lens, 7 elements, 3.805 mm, f/2.2

- lens: US10598895B2/embodiment-1
- source: US10598895B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.2
- half_field_deg: 38.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.805 mm at f/2.2, with a half field of
38.38 degrees.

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
- Half field: 38.375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 1.6229 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.2957 | 0.02 | air | 2 in the patent, asphere |
| 4 | 1.9886 | 0.429 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -132.8099 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.9276 | 0.205 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.5851 | 0.562 | air | 6 in the patent, asphere |
| 8 | 11.1477 | 0.348 | 1.9459 / 17.98 | 7 in the patent, element 4, asphere |
| 9 | 6.3842 | 0.331 | air | 8 in the patent, asphere |
| 10 | -3.4697 | 0.865 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.87 | 0.02 | air | 10 in the patent, asphere |
| 12 | 49.7422 | 0.205 | 1.7292 / 54.67 | 11 in the patent, element 6, asphere |
| 13 | 12.6898 | 0.273 | air | 12 in the patent, asphere |
| 14 | 3.5756 | 0.402 | 1.5388 / 56.07 | 13 in the patent, element 7, asphere |
| 15 | 0.9025 | 0.719 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2681 | -1.1246E-01 | 1.2202E-01 | -1.7685E-01 | -7.2459E-02 | 4.955E-02 | 1.2034E-01 | -6.5153E-02 |
| 3 | -8.348 | 4.4758E-02 | -7.8601E-02 | 1.0492E-01 | -2.9313E-01 | 5.8566E-02 | 1.8107E-01 | -8.4809E-02 |
| 4 | -18.962 | 2.6923E-02 | 5.9818E-02 | 1.5533E-01 | -1.3298E-01 | -6.034E-02 | 1.8636E-01 | -8.611E-02 |
| 5 | -98.504 | -2.6433E-03 | -1.0297E-01 | 7.5748E-02 | 1.262E-01 | 2.793E-02 | 1.1957E-01 | -1.1089E-01 |
| 6 | 0 | -3.6074E-02 | -1.6353E-01 | -9.0603E-03 | 9.3579E-02 | 7.6667E-02 | -5.8682E-02 | 2.5335E-02 |
| 7 | 0 | -4.4444E-02 | -4.7141E-02 | -4.8412E-02 | 4.2623E-02 | 6.7553E-02 | -3.4771E-02 | 1.2558E-02 |
| 8 | 56.271 | -1.3891E-01 | -6.9699E-03 | -1.8851E-02 | 2.6289E-02 | 1.1561E-02 | -3.3738E-02 | 1.5856E-02 |
| 9 | -1.458 | -1.0583E-01 | 7.6343E-04 | 2.6194E-03 | 1.0687E-03 | 1.7383E-03 | -1.5481E-03 | 1.866E-04 |
| 10 | 1.6436 | 1.3948E-02 | 2.1054E-02 | -9.9802E-03 | -2.884E-05 | 1.3467E-03 | 3.6384E-04 | -3.2125E-04 |
| 11 | -2.8139 | -8.1146E-02 | 3.3307E-02 | -4.7333E-04 | -3.3559E-04 | -5.6742E-05 | -3.4846E-06 | -1.6351E-06 |
| 12 | 68.925 | 2.4122E-03 | -1.161E-03 | -1.3635E-04 | -1.79E-04 | 3.0655E-05 | 7.3852E-06 | -8.1133E-07 |
| 13 | 19.309 | -1.1044E-02 | -1.4768E-04 | -8.2184E-05 | 6.8598E-07 | 2.5392E-06 | 4.4111E-07 | 9.8262E-08 |
| 14 | -10.418 | -2.3426E-02 | -3.2202E-04 | 1.5178E-04 | 2.4596E-05 | 1.5596E-06 | -1.9803E-07 | -9.8495E-08 |
| 15 | -4.6726 | -2.4187E-02 | 3.4334E-03 | -4.6377E-04 | 4.0938E-05 | -2.4946E-06 | -2.5154E-08 | 1.1797E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.597 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.591 | mm | 0.0287 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -43.011 | mm | 0.344 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.218 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.937 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.34 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.358 | mm | 0.0189 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.375 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element4` (calculated -16.3766): the patent's table of focal lengths is
  about 1% off the value from the element's own radii, thickness and index.
