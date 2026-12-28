# Miniature camera lens, 6 elements, 3.707 mm, f/2

- lens: US10598899B2/embodiment-2
- source: US10598899B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.707
- f_number: 2
- half_field_deg: 40.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.707 mm at f/2, with a half
field of 40.45 degrees.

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
- Half field: 40.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop in the patent, stop |
| 2 | 1.426 | 0.54 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 6.69666 | 0.104 | air | 2 in the patent, asphere |
| 4 | 7.26262 | 0.24 | 1.6606 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.88337 | 0.223 | air | 4 in the patent, asphere |
| 6 | 8.28941 | 0.399 | 1.5441 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 13.39059 | 0.1 | air | 6 in the patent, asphere |
| 8 | 14.02012 | 0.3 | 1.6398 / 23.27 | 7 in the patent, element 4, asphere |
| 9 | 5.64043 | 0.237 | air | 8 in the patent, asphere |
| 10 | 7.89326 | 0.639 | 1.5441 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -1.50359 | 0.45 | air | 10 in the patent, asphere |
| 12 | -1.79659 | 0.349 | 1.5441 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 2.80996 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.236 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.03001 | -4.9062E-03 | 9.7838E-02 | -3.0189E-01 | 5.1783E-01 | -4.4915E-01 | 2.0283E-01 | -3.9863E-02 |
| 3 | 7.4761 | -1.0102E-01 | 2.0986E-01 | -4.9641E-01 | 1.3373E+00 | -2.3841E+00 | 2.2795E+00 | -8.9454E-01 |
| 4 | 0.65983 | -1.8719E-01 | 2.5401E-01 | -2.9911E-02 | 2.4603E-01 | -1.5992E+00 | 2.4205E+00 | -1.1719E+00 |
| 5 | -2.6424 | -1.4499E-01 | 4.5547E-01 | -9.6951E-01 | 2.0941E+00 | -3.2131E+00 | 2.5924E+00 | -6.9704E-01 |
| 6 | 13.828 | -1.1925E-01 | 1.2842E-01 | -9.838E-01 | 2.2771E+00 | -2.062E+00 | -1.2937E+00 | 2.074E+00 |
| 7 | -1227.6 | -3.5496E-01 | 1.0945E+00 | -3.2933E+00 | 5.2979E+00 | -4.993E+00 | 2.2023E+00 | -1.9272E-01 |
| 8 | -1944.7 | -6.436E-01 | 1.5628E+00 | -3.6124E+00 | 5.6009E+00 | -5.5392E+00 | 3.2378E+00 | -8.3023E-01 |
| 9 | -26.444 | -5.2754E-01 | 7.9042E-01 | -1.0451E+00 | 8.4465E-01 | -2.0723E-01 | -9.7377E-02 | 4.5187E-02 |
| 10 | -64.685 | -1.723E-01 | 2.9639E-02 | 1.3099E-02 | -5.9074E-02 | 4.9503E-02 | -1.4472E-02 | 4.901E-04 |
| 11 | -4.0414 | -1.8994E-02 | -5.114E-02 | 7.2708E-02 | -2.8073E-02 | 2.9036E-03 | 4.7146E-04 | -9.4502E-05 |
| 12 | -8.4749 | -2.387E-01 | 1.6965E-01 | -5.7001E-02 | 1.1966E-02 | -1.6854E-03 | 1.4857E-04 | -6.1267E-06 |
| 13 | -22.391 | -1.0889E-01 | 6.8181E-02 | -3.0296E-02 | 8.5275E-03 | -1.4891E-03 | 1.4461E-04 | -5.9102E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.707 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.214 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.401 | mm | 0.0592 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.922 | mm | 0.311 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.96 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.378 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.962 | mm | 0.0157 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.45 deg | 3.16 | mm | 0.0632 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
