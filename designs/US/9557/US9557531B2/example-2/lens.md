# Miniature camera lens, 6 elements, 4.022 mm, f/2.04

- lens: US9557531B2/example-2
- source: US9557531B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.022
- f_number: 2.04
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.022 mm at f/2.04, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68417 | 0.899 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.18071 | 0.05 | air | asphere |
| 3 | infinity | 0.223 | air | stop |
| 4 | -3.67989 | 0.164 | 1.65 / 21.4 | element 2, asphere |
| 5 | 40.61889 | 0.195 | air | asphere |
| 6 | 2.3051 | 0.594 | 1.54126 / 51.66 | element 3, asphere |
| 7 | 45.5673 | 0.482 | air | asphere |
| 8 | -1.70609 | 0.411 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.03708 | 0.186 | air | asphere |
| 10 | -8.47024 | 0.299 | 1.583 / 30.2 | element 5, asphere |
| 11 | 6.51788 | 0.208 | air | asphere |
| 12 | 7.51066 | 0.386 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.96702 | 0.416 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.1662748 | -8.541143E-03 | 0 | -1.7189834E-01 | 0 | 4.6422647E-01 | 0 | -7.5892782E-01 |
| 2 | 15.7572 | -4.2596419E-02 | 0 | 8.7156265E-03 | 0 | -2.1226758E-01 | 0 | 6.1042416E-01 |
| 4 | -20.053554 | -8.6108724E-02 | 0 | 5.1243774E-01 | 0 | -1.3298766E+00 | 0 | 2.3006721E+00 |
| 5 | 354.78 | -9.2653395E-02 | 0 | 6.3637722E-01 | 0 | -1.2211988E+00 | 0 | 1.7463512E+00 |
| 6 | 3.5890193 | -1.8801415E+00 | 1.8712615E+01 | -1.016824E+02 | 3.2899732E+02 | -6.7064614E+02 | 8.7150986E+02 | -7.0175701E+02 |
| 7 | 1420.9279 | -1.2593846E+00 | 1.0316291E+01 | -4.2633456E+01 | 1.0358013E+02 | -1.5914036E+02 | 1.5693989E+02 | -9.6832808E+01 |
| 8 | -7.5267559 | 6.7413815E-01 | -3.2030214E+00 | -5.1188E+00 | 5.7866339E+01 | -1.5462403E+02 | 2.0960033E+02 | -1.5780203E+02 |
| 9 | -1.14851723 | -1.1953194E+00 | 1.2153457E+01 | -5.5136172E+01 | 1.5069607E+02 | -2.562446E+02 | 2.6936969E+02 | -1.6939258E+02 |
| 10 | 9.824805 | -6.1379076E+00 | 3.6548801E+01 | -1.125753E+02 | 2.2380769E+02 | -2.9888497E+02 | 2.6253789E+02 | -1.44168E+02 |
| 11 | 11.990743 | -6.8227707E+00 | 3.3792454E+01 | -9.438969E+01 | 1.7692871E+02 | -2.2490948E+02 | 1.8782183E+02 | -9.7784954E+01 |
| 12 | 17.267238 | -4.7196714E+00 | 1.9765792E+01 | -4.7151741E+01 | 7.6268701E+01 | -8.4580556E+01 | 6.2386337E+01 | -2.9020572E+01 |
| 13 | -3.1440451 | -7.9742665E-01 | 2.538386E+00 | -5.4069562E+00 | 7.9378298E+00 | -7.6193351E+00 | 4.6373243E+00 | -1.7213884E+00 |

| surface | A11 | A12 | A14 |
|---|---|---|---|
| 1 | 0 | 5.9658338E-01 | -1.9558192E-01 |
| 2 | 0 | -7.7778307E-01 | 3.3026735E-01 |
| 4 | 0 | -2.3754481E+00 | 9.727339E-01 |
| 5 | 0 | -1.6080309E+00 | 6.1629275E-01 |
| 6 | 3.195669E+02 | -6.3025651E+01 | 0 |
| 7 | 3.4329265E+01 | -5.4059723E+00 | 0 |
| 8 | 6.2985543E+01 | -1.0446186E+01 | 0 |
| 9 | 5.8314086E+01 | -8.4546889E+00 | 0 |
| 10 | 4.4681548E+01 | -5.9550003E+00 | 0 |
| 11 | 2.8671804E+01 | -3.6093069E+00 | 0 |
| 12 | 7.6771172E+00 | -8.7933635E-01 | 0 |
| 13 | 3.5550283E-01 | -3.1323911E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.022 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.838 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
