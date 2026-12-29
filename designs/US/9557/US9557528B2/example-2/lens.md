# Miniature camera lens, 5 elements, 3.77 mm, f/2.22

- lens: US9557528B2/example-2
- source: US9557528B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.22.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.835.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -10.346, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.246 | 0.79 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -12.11 | 0.01 | air | asphere |
| 4 | infinity | 0.09 | air | stop |
| 5 | 34.556 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 6 | 3.139 | 0.25 | air | asphere |
| 7 | 6.535 | 0.54 | 1.5447 / 56.2 | element 3, asphere |
| 8 | -12.582 | 0.57 | air | asphere |
| 9 | -3.876 | 0.49 | 1.5447 / 56.2 | element 4, asphere |
| 10 | -1.471 | 0.17 | air | asphere |
| 11 | 9.065 | 0.51 | 1.5447 / 56.2 | element 5, asphere |
| 12 | 1.755 | 0.37 | air | asphere |
| 13 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 14 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.45246 | -1.0932E-02 | 3.6384E-03 | -1.8871E-02 | 1.2051E-02 | -4.4115E-03 | 1.0313E-04 |
| 3 | 49.619 | -3.63E-02 | 1.0895E-01 | -1.9197E-01 | 1.9397E-01 | -1.155E-01 | 2.8105E-02 |
| 5 | 4.0042 | -4.9226E-02 | 1.8739E-01 | -2.187E-01 | 1.3043E-01 | -3.359E-02 | -1.8412E-04 |
| 6 | -9.5512 | -9.3803E-03 | 1.106E-01 | -8.1446E-02 | 2.2637E-02 | -6.5756E-03 | 5.9251E-03 |
| 7 | 24.268 | -6.4209E-02 | -9.1824E-03 | 4.8691E-02 | -6.9118E-02 | 5.2774E-02 | -1.6442E-02 |
| 8 | -25.925 | -3.7441E-02 | 2.7196E-03 | -1.9187E-02 | 8.9742E-03 | 2.3239E-03 | -6.8528E-04 |
| 9 | 3.3241 | 1.5964E-02 | 8.4941E-03 | -6.4774E-03 | -1.4912E-03 | 1.7909E-03 | -2.4621E-04 |
| 10 | -4.9008 | -4.3541E-02 | 3.2728E-02 | -3.0077E-03 | -9.9776E-05 | -3.7246E-04 | 8.1688E-05 |
| 11 | 3.9174 | -9.3039E-02 | 2.365E-02 | -4.5756E-04 | -5.7828E-04 | 8.0939E-05 | -3.2607E-06 |
| 12 | -9.2347 | -5.4027E-02 | 1.3428E-02 | -2.5193E-03 | 2.676E-04 | -9.9631E-06 | -6.7193E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.78 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms, curved image surface.
- The image surface is curved (radius -10.346). The image height is half of the printed 2Y = 5.744
  mm, which the patent measures as an arc along that surface.
- **Doubtful value** `bf` (calculated 0.769396): printed fB = 0.78, the table's last space is 0.77
  (paraxial air length 0.769).
- Field: the patent prints 2.872, measured as an arc along the curved image surface. The height
  above the axis is calculated with the image radius of 10.346.
