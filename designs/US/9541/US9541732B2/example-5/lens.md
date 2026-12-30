# Miniature camera lens, 6 elements, 2.58 mm, f/1.95

- lens: US9541732B2/example-5
- source: US9541732B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.58
- f_number: 1.95
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.58 mm at f/1.95, with a half field of 42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03385 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1765 | 0.3074 | 1.544 / 55.9 | element 1, asphere |
| 2 | 26.7079 | 0.0677 | air | asphere |
| 3 | infinity | 0.0725 | air | stop |
| 4 | 98.6028 | 0.1703 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.4715 | 0.1212 | air | asphere |
| 6 | 6.2334 | 0.4998 | 1.544 / 55.9 | element 3, asphere |
| 7 | -9.8182 | 0.0939 | air | asphere |
| 8 | 42.4789 | 0.1701 | 1.65 / 21.4 | element 4, asphere |
| 9 | 82.5221 | 0.1849 | air | asphere |
| 10 | 77.7306 | 0.4606 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9204 | 0.1943 | air | asphere |
| 12 | -1.5462 | 0.2361 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.1808 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6275789 | 1.4640986E-02 | 5.9300996E-02 | -2.5187072E-01 | 3.6177829E-01 | -3.40305E-01 | 0 | 0 |
| 2 | -5296.2037 | 3.9323888E-02 | -1.0304791E-01 | 2.3234668E-01 | -3.3178812E-01 | 1.5290457E-01 | 0 | 0 |
| 4 | 18349.351 | 1.4229148E-01 | 1.6565813E-01 | -2.2902569E-01 | -1.0521253E-01 | 5.2009408E-01 | 0 | 0 |
| 5 | 2.3333336 | 1.4503673E-01 | 3.6415707E-01 | 2.2370859E-01 | -2.2100181E+00 | 4.3039687E+00 | 0 | 0 |
| 6 | 74.39922 | -1.267412E-01 | -1.3939008E-01 | 5.2953548E-01 | -8.237595E-01 | -1.040459E+00 | 0 | 0 |
| 7 | 167.10447 | -2.4654925E-01 | -2.069658E-01 | 1.6851837E-01 | -6.2640501E-01 | -4.6181512E-01 | 0 | 0 |
| 8 | 2694.7336 | -4.2629012E-01 | -3.0658608E-01 | 2.8965749E-01 | 2.2115683E-02 | -1.3626875E+00 | 0 | 0 |
| 9 | 6284.7739 | -3.7807613E-01 | -1.4471208E-01 | 1.1059731E-01 | 1.3934657E-01 | -3.2662906E-01 | 0 | 0 |
| 10 | -231383.52 | -1.4478526E-01 | -2.7036942E-01 | 1.5849683E+00 | -5.4621138E+00 | 9.1851889E+00 | -7.504186E+00 | 1.7532352E+00 |
| 11 | -5.2366085 | -1.8044968E-01 | 5.3365827E-03 | 5.9169021E-01 | -5.9293E-01 | -1.7229556E-01 | 3.6189509E-01 | -1.0251526E-01 |
| 12 | -3.5873029 | -5.6761133E-01 | 7.4176164E-01 | -7.1844951E-01 | 2.5738528E-01 | 6.4023468E-02 | 7.1957771E-02 | -8.076851E-02 |
| 13 | -12.73541 | -2.8586637E-01 | 3.6214723E-01 | -3.1745292E-01 | 1.6965181E-01 | -6.2153231E-02 | 1.4870886E-02 | -1.6527253E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.58 | mm | 0.0103 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.62 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
