# Miniature camera lens, 6 elements, 4.351 mm, f/2.2

- lens: US10409036B2/embodiment-2
- source: US10409036B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.351
- f_number: 2.2
- half_field_deg: 41.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.351 mm at f/2.2, with a half field of
41.57 degrees.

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
- Half field: 41.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.697 | 0.512 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 5.642 | 0.055 | air | 2 in the patent, asphere |
| 4 | 5.4 | 0.245 | 1.902 / 25.1 | 3 in the patent, element 2, asphere |
| 5 | 2.956 | 0.456 | air | 4 in the patent, asphere |
| 6 | 23.173 | 0.683 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.956 | 0.243 | air | 6 in the patent, asphere |
| 8 | -4.211 | 0.268 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -8.792 | 0.363 | air | 8 in the patent, asphere |
| 10 | 2.47 | 0.599 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 34.038 | 0.876 | air | 10 in the patent, asphere |
| 12 | -1.446 | 0.2 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -11.86 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.139 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10814 | 1.5837E-02 | -3.8655E-03 | 1.2482E-03 | 1.6459E-02 | -7.2173E-03 | 1.8437E-03 | -4.9373E-04 |
| 3 | 18.756 | -1.4493E-01 | 1.3276E-01 | -1.6278E-02 | -2.8661E-02 | 7.6067E-03 | 2.4648E-03 | -6.5808E-03 |
| 4 | 20.679 | -1.5143E-01 | 1.6293E-01 | -5.8459E-02 | -2.1452E-02 | 1.0214E-02 | 9.7693E-03 | -1.3574E-02 |
| 5 | 5.3015 | -5.6221E-02 | 7.8475E-02 | -2.993E-02 | 1.3401E-02 | -3.5707E-02 | 4.2169E-02 | -1.6849E-02 |
| 6 | 0 | -5.2708E-02 | 5.9311E-04 | -2.1767E-02 | -1.0924E-02 | 2.3602E-02 | -3.3057E-02 | 1.7066E-02 |
| 7 | 0.50427 | -6.2364E-02 | -1.5072E-02 | -2.0419E-03 | 9.3568E-04 | -1.1608E-02 | 1.0472E-02 | -3.4377E-03 |
| 8 | -42.101 | -1.2789E-01 | 7.4167E-02 | -1.3209E-02 | -1.4131E-04 | 2.3729E-03 | -1.2892E-03 | 1.7585E-04 |
| 9 | -0.020777 | -1.22E-01 | 6.0181E-02 | -7.8797E-04 | -2.0065E-03 | -2.8923E-04 | 1.1663E-04 | -7.6982E-06 |
| 10 | -3.9264 | -5.4381E-02 | 9.6684E-04 | -7.6692E-04 | -1.1029E-03 | 6.386E-04 | -1.8469E-04 | 2.1459E-05 |
| 11 | -178.77 | 3.3642E-02 | -3.1845E-02 | 9.0493E-03 | -1.5397E-03 | 1.7979E-04 | -1.5742E-05 | 7.675E-07 |
| 12 | -1.543 | 2.1238E-02 | -1.5624E-02 | 5.8456E-03 | -9.8469E-04 | 9.0533E-05 | -4.2273E-06 | 5.6157E-08 |
| 13 | -11.742 | 6.5493E-03 | -7.9749E-03 | 2.6726E-03 | -5.0928E-04 | 5.2828E-05 | -2.6628E-06 | 5.3359E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.351 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.57 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
