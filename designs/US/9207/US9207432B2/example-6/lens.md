# Miniature camera lens, 5 elements, 3.874 mm

- lens: US9207432B2/example-6
- source: US9207432B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.874
- f_number: 2.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.874 mm.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.40302 | 0.536 | 1.535 / 56.3 | element 1, asphere |
| 3 | 94.0264 | 0.12 | air | asphere |
| 4 | -4.38966 | 0.209 | 1.634 / 23.8 | element 2, asphere |
| 5 | 18.6181 | 0.304 | air | asphere |
| 6 | -82.91422 | 0.391 | 1.53 / 55.8 | element 3, asphere |
| 7 | -3.00722 | 0.219 | air | asphere |
| 8 | -0.97817 | 0.252 | 1.614 / 25.6 | element 4, asphere |
| 9 | -1.04567 | 0.497 | air | asphere |
| 10 | -35.04061 | 0.991 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.11564 | 0.342 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1929274 | -3.6582269E-03 | -2.0720866E-02 | -4.7021522E-02 | 3.8758795E-02 | 1.6736319E-02 | -1.8052039E-01 | 0 |
| 3 | 999.9998 | -1.4710005E-02 | -6.6508007E-02 | -2.6685417E-03 | -1.2598288E-01 | -9.7191051E-03 | 7.3743368E-02 | 0 |
| 4 | -11.75949 | 1.1707542E-01 | -9.7558111E-02 | 6.0580496E-02 | -4.8924941E-02 | -3.8113774E-02 | 1.5449045E-01 | 0 |
| 5 | -100.195923 | 1.9059329E-01 | -9.5154517E-02 | 1.7736887E-01 | 5.2135545E-04 | 9.306154E-02 | -5.2231174E-02 | 0 |
| 6 | -98.593801 | -8.364856E-02 | -7.6281678E-02 | 4.4851082E-02 | 1.9608706E-02 | -3.6127539E-02 | 1.1210041E-01 | -1.8047923E-02 |
| 7 | 2.2674032 | 8.2241053E-03 | -4.8470453E-02 | -4.8085668E-03 | 3.2770793E-02 | -2.9901686E-02 | 8.4285463E-03 | 0 |
| 8 | -1.77191586 | 9.7700986E-02 | -2.783954E-02 | 9.0156473E-02 | -9.2510834E-02 | 2.8672641E-02 | 1.0293244E-02 | -1.7776975E-02 |
| 9 | -0.65594056 | 1.4837661E-01 | -1.1526581E-02 | 3.843038E-02 | 6.8806759E-03 | -7.3258955E-03 | -3.0482402E-03 | 1.7246014E-03 |
| 10 | 553.00013 | -1.7983138E-01 | 6.5666068E-02 | -2.5863766E-02 | 1.9159902E-03 | 1.4577133E-03 | 2.5651252E-04 | -4.611742E-05 |
| 11 | -11.493367 | -5.6349214E-02 | 1.5582396E-02 | -3.6036205E-03 | 2.2335691E-04 | 3.4991377E-05 | -5.1336916E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.874 | mm | 0.0155 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.876 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
