# Miniature camera lens, 5 elements, 3.728 mm, f/2.01

- lens: US9400372B2/example-1
- source: US9400372B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.728
- f_number: 2.01
- half_field_deg: 39.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.728 mm at f/2.01, with a half field of 39.08 degrees.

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
- Half field: 39.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.42404 | 0.628 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -10.84071 | 0.101 | air | asphere |
| 4 | -2.34452 | 0.25 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -16.42257 | 0.267 | air | asphere |
| 6 | 5.88404 | 0.25 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 8.19485 | 0.378 | air | asphere |
| 8 | -1.99781 | 0.572 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.17793 | 0.497 | air | asphere |
| 10 | 8.14725 | 0.36 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3287 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.025170823 | -2.9858617E+00 | 5.7987329E+01 | -4.6757139E+02 | 2.0425809E+03 | -5.2066693E+03 | 7.6033393E+03 | -5.4282891E+03 |
| 3 | 1.7648309 | -1.015545E+00 | 2.0076911E+01 | -1.5536528E+02 | 6.4067704E+02 | -1.456472E+03 | 1.5155981E+03 | 4.3138523E+02 |
| 4 | -4.6056066 | 2.8824816E-01 | 1.3404005E+00 | -5.4859706E+00 | 4.9737186E+00 | 3.9894603E+00 | 9.0238827E+00 | -6.1880969E+01 |
| 5 | -10.9999986 | 3.5531213E-01 | 2.3579061E-01 | -2.0368338E+00 | 3.621333E+00 | -1.9767944E+00 | -4.625646E+00 | 7.6843995E+00 |
| 6 | 4.3333697 | -3.7467509E-03 | -9.2030341E-02 | -1.3166643E+00 | 2.5058495E+00 | 3.7925525E+00 | -1.8360908E+01 | 2.1764146E+01 |
| 7 | 8.9987158 | -1.3759376E-01 | 3.816461E-01 | 6.7200434E-01 | -6.6937802E+00 | 1.5001232E+01 | -2.0766593E+01 | 2.4021999E+01 |
| 8 | -0.6451308 | -1.3934698E-01 | 1.6181464E-02 | 9.6779201E+00 | -5.6184751E+01 | 1.5470895E+02 | -2.3500067E+02 | 1.7165267E+02 |
| 9 | -1.25650089 | 1.0315139E-02 | 2.0182278E+00 | -1.379377E+01 | 4.4820613E+01 | -8.1479963E+01 | 8.1010063E+01 | -3.0543779E+01 |
| 10 | 7.1761596 | -3.2831131E-01 | 9.2489318E-02 | 5.2209488E-02 | 3.9015293E-01 | -6.2843586E-01 | 2.2001147E-01 | 1.2795123E-01 |
| 11 | -1.37525122 | -5.7096805E-01 | 2.784974E-01 | 7.3054159E-01 | -1.2919965E+00 | 7.9482645E-01 | 8.4258087E-02 | -4.3272944E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.1169928E+03 | -2.8937747E+03 | 1.0115916E+04 | -1.2104317E+04 | 6.5417212E+03 | -1.3749691E+03 |
| 3 | -2.6121465E+03 | 1.169102E+03 | 3.1027749E+03 | -4.8329815E+03 | 2.7749523E+03 | -5.9663248E+02 |
| 4 | 7.1861642E+01 | 1.7330914E+00 | -1.5942659E+01 | -6.9652134E+01 | 9.1276352E+01 | -3.1328407E+01 |
| 5 | 6.9185498E+00 | -1.5075702E+01 | -2.4545297E+01 | 7.1736418E+01 | -5.8697668E+01 | 1.6620445E+01 |
| 6 | -1.5981394E+01 | 2.5986162E+01 | -1.3657259E+01 | -4.6222883E+01 | 6.8110015E+01 | -2.6881712E+01 |
| 7 | -9.85613E+00 | -3.2003888E+01 | 5.4278462E+01 | -2.4885859E+01 | -4.696586E+00 | 4.6136396E+00 |
| 8 | 5.6261232E+00 | -7.5149715E+01 | -3.6554635E+01 | 1.2838651E+02 | -8.6828181E+01 | 1.9794498E+01 |
| 9 | -1.6319922E+01 | 1.5730489E+01 | 5.8224813E+00 | -1.153911E+01 | 5.0672211E+00 | -7.6369467E-01 |
| 10 | -9.9011195E-02 | -4.2837916E-03 | 3.0504564E-02 | -1.8047133E-02 | 5.2690366E-03 | -6.2901349E-04 |
| 11 | 2.2177576E-01 | 2.214355E-02 | -6.9548878E-02 | 3.1132875E-02 | -6.1938965E-03 | 4.8191846E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.728 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.955 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.24.
