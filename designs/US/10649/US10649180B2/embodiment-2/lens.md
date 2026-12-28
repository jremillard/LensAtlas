# Miniature camera lens, 6 elements, 3.807 mm, f/2.2

- lens: US10649180B2/embodiment-2
- source: US10649180B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.807
- f_number: 2.2
- half_field_deg: 37.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.807 mm at f/2.2, with a half field of
37.97 degrees.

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
- Half field: 37.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.703 | 0.24 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.598 | 0.066 | air | 2 in the patent, asphere |
| 4 | 1.056 | 0.3 | 1.5935 / 67 | 3 in the patent, element 2, asphere |
| 5 | 1.843 | 0.256 | air | 4 in the patent, asphere |
| 6 | 2.843 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.911 | 0.237 | air | 6 in the patent, asphere |
| 8 | 7.072 | 0.833 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.131 | 0.689 | air | 8 in the patent, asphere |
| 10 | -2.474 | 0.4 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -4.539 | 0.217 | air | 10 in the patent, asphere |
| 12 | 1.094 | 0.488 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.891 | 0.535 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6473 | -2.4898E-02 | 6.2437E-02 | 2.0039E-02 | 1.7741E-02 | -1.7911E-01 | 2.658E-01 | -9.1193E-02 |
| 3 | -9.0407 | -2.6239E-01 | 2.6305E-01 | 2.2307E-01 | -5.2603E-01 | 4.7977E-02 | 5.8396E-01 | -2.9182E-01 |
| 4 | 0.019451 | -4.3839E-01 | 1.8262E-01 | -2.0626E-01 | -1.1358E-01 | 1.0138E-01 | 1.3999E-01 | -1.7297E-01 |
| 5 | 0.94916 | 2.6154E-02 | -3.0404E-01 | 1.1871E-01 | 4.8819E-03 | -1.8566E-02 | -4.2518E-02 | 2.0951E-02 |
| 6 | -0.082275 | -2.4233E-01 | 1.5937E-01 | 6.0559E-03 | -1.8002E-02 | -1.6804E-02 | 9.9905E-04 | 7.6933E-03 |
| 7 | -0.24488 | -2.7435E-01 | 2.0509E-01 | -4.1575E-02 | 3.3249E-04 | -7.1625E-03 | 8.6104E-04 | 4.0255E-03 |
| 8 | -37.53 | -2.2262E-02 | -8.6731E-03 | 4.008E-02 | -9.7114E-03 | -8.2651E-03 | 1.6083E-03 | 4.7458E-04 |
| 9 | -1.0664 | -8.1031E-03 | -6.6414E-03 | 9.9125E-03 | 1.5758E-03 | 3.3534E-04 | -2.3285E-04 | -3.8323E-04 |
| 10 | -35.373 | -3.0216E-02 | 8.6075E-03 | -3.7745E-05 | 5.2522E-04 | 2.0893E-05 | -1.0602E-04 | 1.8566E-05 |
| 11 | 1.5685 | 3.0913E-02 | -1.4288E-02 | 4.0062E-03 | 1.641E-05 | -1.2142E-05 | -4.8737E-06 | 0 |
| 12 | -4.916 | -1.0125E-01 | 1.6505E-02 | -2.8522E-03 | 1.6024E-04 | 7.1087E-05 | 1.1977E-05 | -3.3736E-06 |
| 13 | -3.3409 | -6.5218E-02 | 1.455E-02 | -2.225E-03 | 1.2025E-04 | 1.0064E-05 | -1.1847E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.807 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.97 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
