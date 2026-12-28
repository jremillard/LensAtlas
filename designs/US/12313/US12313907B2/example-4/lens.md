# Miniature camera lens, 6 elements, 5.84 mm, f/2.41

- lens: US12313907B2/example-4
- source: US12313907B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.84
- f_number: 2.41
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.84 mm at f/2.41, with a half field of 26.3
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
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6244 | air | stop |
| 2 | 1.4904 | 0.8992 | 1.544 / 55.86 | element 1, asphere |
| 3 | 9.3896 | 0.1238 | air | asphere |
| 4 | 7.0052 | 0.2401 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.4219 | 0.3338 | air | asphere |
| 6 | 6.224 | 0.279 | 1.535 / 55.66 | element 3, asphere |
| 7 | 5.6537 | 0.4639 | air | asphere |
| 8 | infinity | 0.2407 | 1.661 / 20.37 | element 4, asphere |
| 9 | infinity | 0.7708 | air | asphere |
| 10 | 18.7606 | 0.3627 | 1.544 / 55.86 | element 5, asphere |
| 11 | 3.8422 | 0.2458 | air | asphere |
| 12 | -33.4749 | 0.5882 | 1.661 / 20.37 | element 6, asphere |
| 13 | -56.4318 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.505984E-03 | 3.368351E-04 | 1.104571E-02 | -1.239587E-02 | 5.154436E-03 | 0 | 0 |
| 3 | 0 | -6.747949E-02 | 2.031977E-01 | -2.406311E-01 | 1.60384E-01 | -4.615591E-02 | 0 | 0 |
| 4 | 0 | -2.300133E-01 | 6.271848E-01 | -8.477833E-01 | 6.354143E-01 | -1.365681E-01 | -1.18348E-01 | 5.588802E-02 |
| 5 | 0 | -2.287371E-01 | 6.499919E-01 | -7.622255E-01 | 1.774331E-01 | 1.231854E+00 | -1.699964E+00 | 7.223028E-01 |
| 6 | 0 | -2.033308E-01 | 4.630473E-01 | -8.356016E-01 | 1.71879E+00 | -2.146778E+00 | 1.412161E+00 | -3.986553E-01 |
| 7 | 0 | -1.430508E-01 | 3.223782E-01 | -3.374331E-01 | 4.683363E-01 | -3.319245E-01 | 7.10478E-02 | 0 |
| 8 | 0 | -1.702562E-01 | -1.686218E-01 | 7.358079E-01 | -1.210415E+00 | 1.115936E+00 | -5.242396E-01 | 8.999748E-02 |
| 9 | 0 | -1.669569E-01 | 1.574782E-02 | 1.595154E-01 | -2.465203E-01 | 2.192072E-01 | -1.036919E-01 | 1.881833E-02 |
| 10 | 0 | -1.043962E-01 | -5.502716E-02 | 6.822856E-02 | -2.111192E-02 | 1.83753E-03 | 2.25484E-04 | -3.591815E-05 |
| 11 | 0 | -1.013157E-01 | 5.190912E-02 | -4.330722E-02 | 1.893142E-02 | -3.705344E-03 | 2.539463E-04 | 2.281698E-06 |
| 12 | 0 | -1.212251E-01 | 1.930965E-01 | -1.594092E-01 | 6.759275E-02 | -1.543103E-02 | 1.818878E-03 | -8.719303E-05 |
| 13 | 0 | -1.253158E-01 | 1.01008E-01 | -5.545303E-02 | 1.79125E-02 | -3.363726E-03 | 3.461267E-04 | -1.511433E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.84 | mm | 0.0234 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 26.3 deg | 2.91 | mm | 0.0582 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, which
  surfaces belong to an element.
- Six elements: surfaces 8-9 are the fourth lens, aspheric with infinite paraxial radius.
