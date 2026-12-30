# Miniature camera lens, 6 elements, 4.23 mm, f/1.8

- lens: US11835687B2/example-1
- source: US11835687B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 1.8
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 4.23 mm at f/1.8, with a half field of 39.4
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
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.32256 | air | stop |
| 2 | 2.0681955505 | 0.563519 | 1.544503 / 55.98 | element 1, asphere |
| 3 | 7.3337813912 | 0.306777 | air | asphere |
| 4 | 3.1243260029 | 0.214295 | 1.661172 / 20.37 | element 2, asphere |
| 5 | 2.1513824455 | 0.29974 | air | asphere |
| 6 | 10.7816509555 | 0.826979 | 1.544503 / 55.98 | element 3, asphere |
| 7 | -2.3831621211 | 0.1 | air | asphere |
| 8 | -1.4596546128 | 0.576916 | 1.614220 / 25.58 | element 4, asphere |
| 9 | -2.0490353604 | 0.127602 | air | asphere |
| 10 | 1.7382937100 | 0.336041 | 1.544503 / 55.98 | element 5, asphere |
| 11 | 1.6198250829 | 0.542442 | air | asphere |
| 12 | 2.3461807450 | 0.477012 | 1.534809 / 55.66 | element 6, asphere |
| 13 | 1.3399343912 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.563000 / 51.30 | filter or cover glass |
| 15 | infinity | 0.675731 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1301656 | -8.619535E-03 | 3.550011E-02 | -1.017989E-01 | 1.712208E-01 | -1.667755E-01 | 8.618011E-02 | -1.886164E-02 |
| 3 | 21.74437 | -3.703819E-02 | -2.310587E-02 | 1.046523E-01 | -1.708179E-01 | 1.379851E-01 | -5.760555E-02 | 8.861338E-03 |
| 4 | -6.271292 | -1.694624E-01 | 7.226643E-02 | 1.853093E-03 | 5.894108E-03 | -5.612144E-02 | 5.499701E-02 | -1.766574E-02 |
| 5 | -2.46858 | -1.418493E-01 | 5.458461E-02 | 6.332113E-02 | -8.833928E-02 | 3.015506E-02 | 1.404854E-02 | -8.053149E-03 |
| 6 | 49.5 | -3.791333E-02 | 7.466507E-02 | -2.793029E-01 | 4.628196E-01 | -4.451158E-01 | 2.234379E-01 | -4.346541E-02 |
| 7 | 1.073744 | -8.413618E-02 | 3.832199E-01 | -7.022542E-01 | 7.006457E-01 | -3.86471E-01 | 1.107118E-01 | -1.278436E-02 |
| 8 | -1.131352 | -7.961701E-03 | 3.376557E-01 | -6.753816E-01 | 7.159752E-01 | -4.065482E-01 | 1.183031E-01 | -1.402624E-02 |
| 9 | -0.1529491 | 2.963999E-02 | -6.294817E-03 | 1.812434E-02 | -1.465104E-02 | 9.938642E-03 | -3.254295E-03 | 3.721011E-04 |
| 10 | -2.183939 | -2.299094E-02 | -7.738778E-02 | 7.684856E-02 | -5.478554E-02 | 2.193696E-02 | -4.482131E-03 | 3.658166E-04 |
| 11 | -1.034849 | -6.288714E-02 | 1.008038E-03 | -6.417745E-03 | 4.849101E-03 | -1.352539E-03 | 1.630956E-04 | -7.187193E-06 |
| 12 | -15.86085 | -2.002712E-01 | 9.136109E-02 | -1.639575E-02 | 6.893237E-06 | 3.746315E-04 | -4.496063E-05 | 1.665291E-06 |
| 13 | -6.506765 | -1.19075E-01 | 5.321186E-02 | -1.586379E-02 | 2.742984E-03 | -2.466083E-04 | 8.86125E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
