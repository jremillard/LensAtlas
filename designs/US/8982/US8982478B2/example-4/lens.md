# Miniature camera lens, 5 elements, 4.24 mm

- lens: US8982478B2/example-4
- source: US8982478B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.4
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.24 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.6456 | 0.728 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 48.0664 | 0.102 | air | asphere |
| 4 | 76.001 | 0.361 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.4441 | 0.311 | air | asphere |
| 6 | 3.0909 | 0.31 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 4.1472 | 0.494 | air | asphere |
| 8 | -3.0817 | 0.382 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -4.414 | 0.132 | air | asphere |
| 10 | 1.1737 | 0.499 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.0455 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -23.1223 | -3.0661E-02 | 8.1788E-01 | -8.29328E-01 | 1.38771E+00 | -1.58247E+01 | 6.16707E+01 | -1.1775E+02 |
| 3 | 975.09 | -1.25823E-02 | -1.06353E-02 | 3.38443E-01 | -1.93971E+00 | 4.09575E+00 | -3.48099E+00 | 1.36495E+00 |
| 4 | -1053.14 | 6.46335E-03 | -4.68301E-02 | -1.15373E-01 | 1.85811E+00 | -7.5101E+00 | 1.43611E+01 | -1.05106E+01 |
| 5 | -1.247953 | 3.44177E-02 | -2.25718E-01 | 6.02536E-01 | -8.59549E-01 | 5.59374E-01 | 5.33842E-01 | -1.03101E+00 |
| 6 | -81.9236 | -8.066E-02 | 9.08445E-01 | -2.66617E+00 | 3.74952E+00 | -3.25196E+00 | 1.54687E+00 | -1.48377E+00 |
| 7 | -41.391 | 2.46493E-02 | -1.31637E-01 | 8.38427E-01 | -1.99122E+00 | 1.08536E+00 | 6.80206E-01 | 6.05992E-01 |
| 8 | -87.6124 | -1.64655E-01 | 7.262E-01 | -1.07381E+00 | 1.18674E+00 | -6.93271E-01 | -8.99337E-01 | 8.9586E-01 |
| 9 | -21.8212 | -2.88237E-02 | -4.5802E-01 | 1.66869E+00 | 2.19994E-01 | -7.70023E+00 | 1.44667E+01 | -1.40306E+01 |
| 10 | -36.5114 | 5.9129E-01 | -7.85842E-01 | -1.53942E-01 | 8.77829E-01 | -5.54386E-01 | -1.9358E-01 | 3.50534E-01 |
| 11 | -4.6095 | 2.48946E-01 | -1.39312E+00 | 3.47528E+00 | -5.43178E+00 | 5.00594E+00 | -2.42302E+00 | 3.07306E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.19149E+02 | -5.35301E+01 | 2.53106E+00 | -1.26421E+01 | 3.08315E+01 | -1.9872E+01 | 4.23219E+00 |
| 3 | -5.35952E+00 | 1.10811E+01 | -6.52155E+00 | -2.15542E+00 | 2.82575E+00 | 3.10206E-01 | -6.12873E-01 |
| 4 | -3.03285E+00 | -6.11516E-01 | 2.31587E+01 | -2.77712E+01 | 9.72692E+00 | 1.92615E+00 | -1.43674E+00 |
| 5 | 7.42976E-01 | -1.87231E+00 | 3.0459E+00 | -1.6346E+00 | -2.71954E-01 | 6.82638E-01 | -2.63106E-01 |
| 6 | 4.98099E+00 | -5.92089E+00 | -8.40973E-02 | 4.81139E+00 | -3.49611E+00 | 1.12521E+00 | -2.07764E-01 |
| 7 | -2.48509E+00 | 9.99988E-01 | 7.49761E-01 | -4.23847E-01 | 7.37991E-02 | -1.95774E-01 | 1.05976E-01 |
| 8 | 1.01133E+00 | -1.16606E+00 | -3.36234E-01 | 6.92828E-01 | -1.6687E-01 | -4.64057E-02 | 1.83182E-02 |
| 9 | 9.87605E+00 | -8.98557E+00 | 1.06707E+01 | -9.53724E+00 | 5.18913E+00 | -1.53799E+00 | 1.90728E-01 |
| 10 | -1.14058E-01 | 1.96864E-02 | -2.05453E-02 | 6.18016E-03 | 2.35002E-03 | -1.17051E-03 | 1.08462E-04 |
| 11 | 1.43174E-01 | 8.79532E-02 | -1.39558E-01 | 5.22152E-02 | -4.8354E-03 | -1.24948E-03 | 2.34427E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.35 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Two coefficients are read as misprints because the same terms in the other examples of the patent
  are nearly equal: A5 of surface 7 (printed 6.38427E-01) as 8.38427E-01 and A11 of surface 11
  (printed 3.79532E-02) as 8.79532E-02.
- **Doubtful value** `bf` (calculated 1.3439): paraxial focus of the printed rounded data is 1.344
  against printed Bf 1.35.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
