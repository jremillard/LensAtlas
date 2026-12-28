# Miniature camera lens, 7 elements, 5.445 mm, f/1.85

- lens: US11971524B2/embodiment-1
- source: US11971524B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.445
- f_number: 1.85
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.445 mm at f/1.85, with a half field
of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.669 | air | stop in the patent, stop |
| 2 | 1.908 | 0.785 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 6.029 | 0.27 | air | 2 in the patent, asphere |
| 4 | 9.131 | 0.248 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.731 | 0.307 | air | 4 in the patent, asphere |
| 6 | -90.443 | 0.27 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | -193.038 | 0.04 | air | 6 in the patent, asphere |
| 8 | 9.55 | 0.304 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 9.338 | 0.441 | air | 8 in the patent, asphere |
| 10 | 11.466 | 0.365 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 10.367 | 0.399 | air | 10 in the patent, asphere |
| 12 | 2.365 | 0.522 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 5.604 | 0.915 | air | 12 in the patent, asphere |
| 14 | -2.126 | 0.453 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | -119.049 | 0.5 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.061 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.067 | 1.6435E-02 | 1.8061E-02 | -4.37E-02 | 7.9016E-02 | -8.825E-02 | 6.1898E-02 | -2.6493E-02 |
| 3 | -85.876 | 3.8115E-02 | -5.8649E-02 | 8.4219E-02 | -1.0759E-01 | 1.0238E-01 | -6.6303E-02 | 2.7051E-02 |
| 4 | -38.598 | -2.8292E-02 | 2.2918E-04 | 3.5948E-02 | -4.5836E-02 | 3.6388E-02 | -1.4626E-02 | 5.0062E-04 |
| 5 | 9.8259 | -3.5184E-02 | 8.3818E-02 | -3.6366E-01 | 1.0616E+00 | -1.8083E+00 | 1.8718E+00 | -1.1559E+00 |
| 6 | 76.7 | 1.1673E-02 | 5.7986E-02 | -4.5942E-01 | 1.2806E+00 | -2.1058E+00 | 2.119E+00 | -1.2847E+00 |
| 7 | -5.4395 | 8.2832E-03 | -1.6424E-02 | -2.801E-02 | 5.814E-02 | -4.534E-02 | 1.0695E-02 | 4.7939E-03 |
| 8 | -25.231 | -9.2062E-02 | 3.6878E-02 | -6.1512E-02 | 9.5818E-02 | -8.7512E-02 | 5.7744E-02 | -2.4616E-02 |
| 9 | 10.52 | -9.6399E-02 | 6.8291E-02 | -1.2802E-01 | 1.6467E-01 | -1.3598E-01 | 7.3116E-02 | -2.3572E-02 |
| 10 | 11.281 | -7.9137E-02 | 1.0482E-01 | -1.3711E-01 | 1.2334E-01 | -8.1832E-02 | 3.6498E-02 | -1.0195E-02 |
| 11 | -35.294 | -1.2503E-01 | 1.0893E-01 | -7.7253E-02 | 4.1319E-02 | -1.7527E-02 | 5.2559E-03 | -9.6873E-04 |
| 12 | -1.9961 | -4.9115E-02 | -1.5048E-03 | 2.3036E-04 | 3.7737E-04 | -3.2962E-04 | 1.1709E-04 | -1.9209E-05 |
| 13 | -6.1583 | 3.5049E-02 | -4.7309E-02 | 2.0648E-02 | -6.1006E-03 | 1.2452E-03 | -1.6673E-04 | 1.3804E-05 |
| 14 | -4.3271 | -4.0098E-02 | 9.8409E-03 | -1.7308E-04 | -2.4156E-04 | 4.3669E-05 | -3.7792E-06 | 1.853E-07 |
| 15 | -119.03 | -2.425E-02 | 1.8801E-03 | 1.0293E-03 | -3.4275E-04 | 4.8697E-05 | -3.9296E-06 | 1.8738E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.332E-03 | -6.5336E-04 |
| 3 | -6.2118E-03 | 6.051E-04 |
| 4 | 1.7876E-03 | -4.502E-04 |
| 5 | 3.9129E-01 | -5.5671E-02 |
| 6 | 4.2974E-01 | -6.065E-02 |
| 7 | -3.1073E-03 | 5.0297E-04 |
| 8 | 5.6634E-03 | -5.2708E-04 |
| 9 | 4.0564E-03 | -2.8523E-04 |
| 10 | 1.6096E-03 | -1.0888E-04 |
| 11 | 9.6131E-05 | -3.9087E-06 |
| 12 | 1.4813E-06 | -4.3777E-08 |
| 13 | -6.404E-07 | 1.2794E-08 |
| 14 | -4.9751E-09 | 5.7082E-11 |
| 15 | -4.9081E-09 | 5.406E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.445 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.6 deg | 5.127 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
