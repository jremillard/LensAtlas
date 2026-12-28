# Wide-angle lens, 5 elements, 2.53 mm, f/2.28

- lens: US11774711B2/embodiment-5
- source: US11774711B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.28
- half_field_deg: 50.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.53 mm at f/2.28, with a half field of
50.6 degrees.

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
- Half field: 50.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.043 | air | stop in the patent, stop |
| 2 | 3.155 | 0.383 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 7.148 | 0.145 | air | 2 in the patent, asphere |
| 4 | 4.606 | 0.429 | 1.6612 / 20.5 | 3 in the patent, element 2, asphere |
| 5 | 5.043 | 0.244 | air | 4 in the patent, asphere |
| 6 | -6.501 | 0.785 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -1.14 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.274 | 0.28 | 1.6612 / 20.5 | 7 in the patent, element 4, asphere |
| 9 | 3.134 | 0.292 | air | 8 in the patent, asphere |
| 10 | 1.324 | 0.326 | 1.6397 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 0.804 | 0.569 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.407 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 18.532 | -1.5648E-01 | 1.48E-01 | -3.8173E+00 | 2.4641E+01 | -8.8895E+01 | 1.587E+02 | -1.1588E+02 |
| 3 | 8.7807 | -3.4979E-01 | 1.3745E-01 | -1.8747E+00 | 5.5951E+00 | -9.8352E+00 | 7.9613E+00 | -1.5373E+00 |
| 4 | -32.566 | -3.1119E-01 | -4.0509E-01 | 5.9004E-01 | -4.3898E+00 | 1.1523E+01 | -1.4514E+01 | 7.6678E+00 |
| 5 | -0.30259 | -7.2077E-02 | -1.741E-01 | 2.7538E-01 | -1.0642E+00 | 2.5293E+00 | -3.2084E+00 | 2.0264E+00 |
| 6 | 16.637 | -4.5512E-03 | 3.65E-01 | -5.4031E-01 | 4.9858E-01 | -3.1169E-01 | 1.2446E-01 | -2.6693E-02 |
| 7 | -0.50472 | -3.1207E-01 | 1.7359E+00 | -4.6656E+00 | 8.5729E+00 | -1.0671E+01 | 8.9168E+00 | -4.7E+00 |
| 8 | -98.783 | 2.5187E-01 | -1.2738E-01 | -4.085E-01 | 8.775E-01 | -8.6274E-01 | 4.6922E-01 | -1.3586E-01 |
| 9 | 0.67487 | 4.7753E-01 | -1.0359E+00 | 1.2634E+00 | -1.0369E+00 | 5.6653E-01 | -2.0087E-01 | 4.4131E-02 |
| 10 | -0.82749 | -1.645E-02 | -3.9374E-01 | 4.054E-01 | -2.2342E-01 | 8.185E-02 | -2.0533E-02 | 3.3395E-03 |
| 11 | -1.018 | -3.7069E-01 | 9.1242E-02 | 3.487E-02 | -4.3239E-02 | 1.9394E-02 | -4.8842E-03 | 7.1809E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -5.1105E-01 | 0 |
| 6 | 0 | 0 |
| 7 | 1.387E+00 | -1.7311E-01 |
| 8 | 1.6286E-02 | 0 |
| 9 | -5.4423E-03 | 2.8767E-04 |
| 10 | -3.12E-04 | 1.2566E-05 |
| 11 | -5.7436E-05 | 1.9283E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.6 deg | 2.911 | mm | 0.0582 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
