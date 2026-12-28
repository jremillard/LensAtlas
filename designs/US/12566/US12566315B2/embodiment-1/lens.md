# Telephoto lens, 4 elements, 11.781 mm, f/3.47

- lens: US12566315B2/embodiment-1
- source: US12566315B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.781
- f_number: 3.47
- half_field_deg: 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 11.781 mm at f/3.47, with a half field of 9.75
degrees.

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
- Half field: 9.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.37 | air | stop in the patent, stop |
| 2 | 3.493 | 1.63 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -5.152 | 0.069 | air | 2 in the patent, asphere |
| 4 | -3.134 | 0.88 | 1.6153 / 25.94 | 3 in the patent, element 2, asphere |
| 5 | -11.329 | 1.704 | air | 4 in the patent, asphere |
| 6 | -11.28 | 0.75 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 7.692 | 0.05 | air | 6 in the patent, asphere |
| 8 | 3.58 | 0.98 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 3.867 | 3.842 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.925 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.78213 | -6.8316E-03 | -7.0974E-04 | -1.0048E-03 | 1.1105E-03 | -8.4782E-04 | 3.9447E-04 | -1.1135E-04 |
| 3 | -10.09 | 9.8306E-03 | -1.9286E-02 | 1.402E-02 | 3.3538E-04 | -1.0381E-02 | 8.4865E-03 | -3.2508E-03 |
| 4 | -17.269 | -9.8677E-03 | 1.5071E-02 | -1.8008E-02 | 2.336E-02 | -2.3432E-02 | 1.4153E-02 | -4.9847E-03 |
| 5 | -65.115 | 2.9232E-02 | -1.7781E-02 | 1.3736E-02 | -1.4583E-02 | 1.0561E-02 | -4.7616E-03 | 1.2301E-03 |
| 6 | -7.6779 | 6.1516E-02 | -5.8464E-02 | 1.918E-02 | 4.1559E-02 | -1.3021E-01 | 1.7302E-01 | -1.2936E-01 |
| 7 | 26.096 | 1.004E-01 | -2.4607E-01 | 5.3939E-01 | -8.7721E-01 | 1.0016E+00 | -7.9702E-01 | 4.0763E-01 |
| 8 | 0.16383 | -6.2455E-03 | -1.6169E-01 | 4.4568E-01 | -7.7068E-01 | 9.2909E-01 | -7.7052E-01 | 4.0655E-01 |
| 9 | -59.355 | 7.1917E-02 | -2.0167E-01 | 3.7432E-01 | -5.2926E-01 | 5.4314E-01 | -3.8382E-01 | 1.752E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.7354E-05 | -1.1562E-06 |
| 3 | 6.3425E-04 | -5.091E-05 |
| 4 | 9.5604E-04 | -7.7422E-05 |
| 5 | -1.5017E-04 | 4.4204E-06 |
| 6 | 5.2615E-02 | -9.0372E-03 |
| 7 | -1.163E-01 | 1.3687E-02 |
| 8 | -1.1991E-01 | 1.4834E-02 |
| 9 | -4.6186E-02 | 5.3164E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.781 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.75 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
