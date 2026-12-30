# Miniature camera lens, 5 elements, 3.99 mm, f/2.1

- lens: US10859800B2/example-3
- source: US10859800B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.1
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 3.99 mm at f/2.1, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.585 | 0.64829 | 1.548 / 55.57 | element 1, asphere |
| 3 | 5.79685 | 0.04354 | air | asphere |
| 4 | 5.62707 | 0.228 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.31593 | 0.37372 | air | asphere |
| 6 | 6.48151 | 0.36035 | 1.535 / 55.66 | element 3, asphere |
| 7 | 11.92532 | 0.3668 | air | asphere |
| 8 | -2.70723 | 0.46994 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.60204 | 0.02 | air | asphere |
| 10 | infinity | 0.40143 | 1.661 / 20.37 | asphere |
| 11 | infinity | 0.23914 | air | asphere |
| 12 | 3.56715 | 0.51206 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.29781 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.73341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.04186112 | -5.76322E-03 | -2.672447E-03 | -2.845398E-02 | 2.699524E-02 | -3.05675E-02 | 0 | 0 |
| 3 | 0 | -3.929316E-01 | 7.598335E-01 | -7.917816E-01 | 3.457254E-01 | -4.841825E-02 | 0 | 0 |
| 4 | 0 | -4.419358E-01 | 1.073598E+00 | -1.142317E+00 | 6.012876E-01 | -1.078655E-01 | 0 | 0 |
| 5 | 2.692548 | -1.624167E-01 | 5.073494E-01 | -5.203484E-01 | 3.051486E-01 | -3.467813E-02 | 0 | 0 |
| 6 | -22.78622 | -1.351151E-01 | -1.319718E-01 | 4.332744E-01 | -7.443387E-01 | 6.188508E-01 | -1.627232E-01 | 0 |
| 7 | 0 | -9.527946E-02 | -1.124166E-01 | 1.8631E-01 | -2.425444E-01 | 1.717888E-01 | -3.47128E-02 | 0 |
| 8 | 1.235409 | -6.981845E-02 | 2.818156E-01 | -5.191439E-01 | 4.571964E-01 | -1.752398E-01 | 1.871747E-02 | 1.925167E-03 |
| 9 | -1.790604 | 3.307993E-02 | -3.772421E-03 | -1.732586E-01 | 2.727359E-01 | -1.617803E-01 | 4.311316E-02 | -4.375018E-03 |
| 10 | 0 | 2.587836E-01 | -4.226901E-01 | 2.674038E-01 | -7.928832E-02 | 9.254363E-04 | 4.578216E-03 | -6.756438E-04 |
| 11 | 0 | 2.679405E-01 | -3.988646E-01 | 2.683288E-01 | -1.097681E-01 | 2.683413E-02 | -3.544283E-03 | 1.93544E-04 |
| 12 | 0.1492406 | -2.097243E-01 | 1.360395E-02 | 2.819196E-02 | -1.063559E-02 | 1.693992E-03 | -1.288808E-04 | 3.788195E-06 |
| 13 | -5.984861 | -1.295687E-01 | 4.567583E-02 | -1.359176E-02 | 3.7716E-03 | -7.392429E-04 | 7.731902E-05 | -3.162844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 38.5 deg | 3.26 | mm | 0.0652 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
