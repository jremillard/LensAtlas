# Miniature camera lens, 5 elements, 3.76 mm, f/2.4

- lens: US9036275B2/example-1
- source: US9036275B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Image optical system, imaging
device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.76
mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.518 | 0.64 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -1000 | 0.05 | air | asphere |
| 4 | 1000 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 3.261 | 0.37 | air | asphere |
| 6 | 2.824 | 0.32 | 1.6347 / 23.9 | element 3, asphere |
| 7 | 2.95 | 0.47 | air | asphere |
| 8 | -6.525 | 0.59 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.101 | 0.3 | air | asphere |
| 10 | -2.051 | 0.45 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 2.041 | 0.29 | air | asphere |
| 12 | infinity | 0.25 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.396922 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.29027 | -8.2313E-03 | -8.1388E-03 | -5.1285E-02 | 2.968E-02 | 1.4629E-02 | -9.0037E-02 |
| 3 | 30 | -3.1504E-02 | -8.1896E-02 | 2.207E-02 | -4.0338E-02 | -2.8723E-02 | 2.7019E-02 |
| 4 | -30 | 2.9457E-02 | 4.2102E-02 | -7.3497E-02 | 1.6392E-02 | 4.1296E-02 | 5.0101E-03 |
| 5 | -23.076 | 1.1688E-01 | 6.485E-02 | -4.2136E-02 | 8.056E-03 | 5.4432E-02 | 4.5283E-03 |
| 6 | -10.345 | -1.3848E-01 | 1.9916E-02 | -3.5742E-03 | -3.1539E-02 | 2.2239E-02 | -1.4677E-02 |
| 7 | -8.952 | -1.026E-01 | -1.5702E-02 | 1.4854E-02 | -3.2073E-03 | -7.7848E-03 | 6.762E-03 |
| 8 | 14.64 | 3.9661E-03 | 1.8337E-02 | -2.3554E-02 | -1.5677E-03 | 4.4238E-03 | -5.3943E-04 |
| 9 | -2.5327 | 2.3128E-02 | 3.5049E-02 | -1.1184E-02 | -4.1345E-04 | 3.1353E-04 | -2.0704E-05 |
| 10 | -8.7569 | -5.1776E-02 | 1.9266E-02 | 1.0403E-05 | -4.5571E-04 | -9.6053E-06 | 7.2089E-06 |
| 11 | -11.328 | -6.4293E-02 | 1.8975E-02 | -4.0948E-03 | 3.56E-04 | -1.0395E-05 | 7.3044E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
