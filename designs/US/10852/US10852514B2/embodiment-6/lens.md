# Miniature camera lens, 5 elements, 3.56 mm, f/2.1

- lens: US10852514B2/embodiment-6
- source: US10852514B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.56
- f_number: 2.1
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.56 mm at f/2.1, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop |
| 2 | 1.414 | 0.576 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.749 | 0.053 | air | asphere |
| 4 | 4.901 | 0.22 | 1.669 / 19.4 | element 2, asphere |
| 5 | 2.808 | 0.185 | air | asphere |
| 6 | infinity | 0.132 | air |  |
| 7 | 389.016 | 0.496 | 1.544 / 56 | element 3, asphere |
| 8 | -38.57 | 0.336 | air | asphere |
| 9 | 17.01 | 0.412 | 1.544 / 56 | element 4, asphere |
| 10 | -2.709 | 0.908 | air | asphere |
| 11 | -2.354 | 0.392 | 1.534 / 55.9 | element 5, asphere |
| 12 | 3.3 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.123 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.092 | 1.3172E-01 | -1.5949E-04 | -1.1438E-01 | 2.6223E-01 | -2.4497E-01 | 7.108E-02 | 0 |
| 3 | -9.428 | -3.1032E-01 | 6.0209E-01 | -2.3073E-01 | -1.0508E+00 | 1.7022E+00 | -8.2404E-01 | 0 |
| 4 | -52.731 | -3.0555E-01 | 6.8298E-01 | 2.4003E-01 | -2.6527E+00 | 3.6649E+00 | -1.6642E+00 | 0 |
| 5 | -1.3762 | -1.0792E-01 | 3.9371E-01 | 3.8739E-01 | -2.4161E+00 | 3.5746E+00 | -1.757E+00 | 0 |
| 7 | 0 | -1.6354E-01 | -3.1366E-02 | 5.4903E-01 | -1.6367E+00 | 1.8573E+00 | -6.579E-01 | -1.6949E-01 |
| 8 | 0 | -1.9172E-01 | 8.7678E-02 | -1.5347E-01 | 6.2609E-02 | 1.1701E-01 | -1.896E-01 | 8.1219E-02 |
| 9 | 0 | -6.8286E-02 | -1.541E-01 | 4.7276E-01 | -1.1225E+00 | 1.5153E+00 | -1.218E+00 | 5.7652E-01 |
| 10 | -15.109 | -5.9684E-02 | -5.3927E-02 | 2.2627E-01 | -4.3969E-01 | 4.4583E-01 | -2.4442E-01 | 7.4106E-02 |
| 11 | -0.99463 | -1.5489E-01 | 9.2418E-02 | -4.307E-02 | 2.4821E-02 | -9.8148E-03 | 2.2727E-03 | -3.0325E-04 |
| 12 | 0 | -1.4685E-01 | 7.467E-02 | -3.4447E-02 | 1.1841E-02 | -2.8183E-03 | 4.2951E-04 | -3.8701E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.4568E-01 | 1.4936E-02 |
| 10 | -1.1753E-02 | 7.6271E-04 |
| 11 | 2.1788E-05 | -6.5546E-07 |
| 12 | 1.8266E-06 | -3.3489E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.26 | mm | 0.0821 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 64.53 | mm | 0.516 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
