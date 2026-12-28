# Miniature camera lens, 5 elements, 4.019 mm, f/2.4

- lens: US9207436B2/example-4
- source: US9207436B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.019
- f_number: 2.4
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.019
mm at f/2.4, with a half field of 34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.205 | air | stop |
| 2 | 1.44273 | 0.663 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 30.61574 | 0.047 | air | asphere |
| 4 | 13.34462 | 0.281 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.84036 | 0.468 | air | asphere |
| 6 | -32.90528 | 0.3 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 13.02737 | 0.273 | air | asphere |
| 8 | -2.41452 | 0.702 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.04 | 0.351 | air | asphere |
| 10 | -9.75011 | 0.395 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 2.46983 | 0.557 | air | asphere |
| 12 | infinity | 0.308 | 1.567 / 37.8 |  |
| 13 | infinity | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.025129599 | -7.7483797E-02 | 7.5839636E-01 | -5.0547213E+00 | 3.3883321E+01 | -1.9348512E+02 | 8.2139456E+02 | -2.5139822E+03 |
| 3 | -2056.9632 | -1.3517343E-01 | 6.4869594E-01 | -1.1802514E+00 | -1.2178931E+00 | 8.0153271E+00 | -8.9091898E+00 | -4.4406342E+00 |
| 4 | -13.28608 | -6.1558626E-02 | 1.6121805E-01 | -3.8004262E-01 | 8.7255396E+00 | -7.7165532E+01 | 3.6883599E+02 | -1.1490553E+03 |
| 5 | -0.85021214 | 5.3958015E-02 | -4.411927E-01 | 2.0506983E+00 | -4.1090198E+00 | 1.7788519E+00 | 8.3403789E+00 | -1.3960354E+01 |
| 6 | -8544113.5 | -1.1423387E-01 | 6.5897492E-01 | -3.3971516E+00 | 6.5944516E+00 | -2.9439391E+00 | -1.1496948E+01 | 1.9358676E+01 |
| 7 | 16.48038 | 1.8668411E-02 | -5.4001714E-01 | 3.6071382E+00 | -2.3007281E+01 | 1.0246321E+02 | -3.2832497E+02 | 7.7187254E+02 |
| 8 | -0.48968694 | -7.68884E-02 | 4.1128679E-02 | 5.0566435E-01 | -6.138026E+00 | 2.7260121E+01 | -7.7671428E+01 | 1.5922368E+02 |
| 9 | -1.21197286 | -1.5466354E-01 | 3.9740014E-01 | -8.3190323E-01 | 3.9681151E+00 | -1.5804993E+01 | 4.0194855E+01 | -7.1164288E+01 |
| 10 | -2.9901188 | -9.562572E-02 | 4.0436516E-01 | -1.1445096E+00 | 2.9824088E+00 | -6.7863016E+00 | 1.1977779E+01 | -1.5694918E+01 |
| 11 | -1.39996638 | 2.6231146E-01 | -9.9188759E-01 | 1.5142866E+00 | -1.9405733E+00 | 2.809033E+00 | -4.1561288E+00 | 4.9289611E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6018511E+03 | -9.1744329E+03 | 1.0988695E+04 | -9.3793911E+03 | 5.3946389E+03 | -1.8677649E+03 | 2.929648E+02 |
| 3 | 1.1198507E+01 | -1.5426975E+00 | 1.0383227E+01 | -4.0140457E+01 | 4.3669715E+01 | -1.925047E+01 | 2.8096509E+00 |
| 4 | 2.5368858E+03 | -4.1061098E+03 | 4.8733371E+03 | -4.1257663E+03 | 2.3498585E+03 | -8.0314591E+02 | 1.2391292E+02 |
| 5 | 4.6850974E+00 | 3.1861085E-01 | 1.1112778E+01 | -1.2673989E+01 | -3.0853121E+00 | 9.9270765E+00 | -3.7573645E+00 |
| 6 | -4.8117065E+00 | -7.5709122E+00 | -6.9118379E+00 | 2.2199749E+01 | -1.5208167E+01 | 3.593663E+00 | -1.868024E-01 |
| 7 | -1.3383188E+03 | 1.7046632E+03 | -1.572136E+03 | 1.0193678E+03 | -4.3979067E+02 | 1.1312791E+02 | -1.3107072E+01 |
| 8 | -2.4084471E+02 | 2.6872889E+02 | -2.186779E+02 | 1.2681282E+02 | -4.9959734E+01 | 1.202989E+01 | -1.3314366E+00 |
| 9 | 9.2222865E+01 | -8.8384906E+01 | 6.1745498E+01 | -3.041922E+01 | 9.9691247E+00 | -1.9420591E+00 | 1.6896864E-01 |
| 10 | 1.4992222E+01 | -1.0319961E+01 | 5.0434429E+00 | -1.7025919E+00 | 3.768263E-01 | -4.9153746E-02 | 2.8643891E-03 |
| 11 | -4.2717352E+00 | 2.6560398E+00 | -1.1739827E+00 | 3.6091529E-01 | -7.3491893E-02 | 8.9156079E-03 | -4.8696699E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.019 | mm | 0.0161 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.757 | mm | 0.0221 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.756 | mm | 0.046 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.162 | mm | 0.121 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.841 | mm | 0.0227 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.576 | mm | 0.0286 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.267 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
