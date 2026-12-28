# Miniature camera lens, 7 elements, 8.446 mm, f/1.75

- lens: US12730283B2/embodiment-4
- source: US12730283B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.446
- f_number: 1.75
- half_field_deg: 42.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 8.446 mm at f/1.75, with a
half field of 42.29 degrees.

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
- Half field: 42.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.044 | air | stop in the patent, stop |
| 2 | 3.602 | 1.06 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 12.648 | 0.33 | air | 2 in the patent, asphere |
| 4 | 10.027 | 0.289 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 8.612 | 0.78 | air | 4 in the patent, asphere |
| 6 | -31.576 | 0.329 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 108.253 | 0.034 | air | 6 in the patent, asphere |
| 8 | 36.424 | 0.78 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -16.465 | 0.868 | air | 8 in the patent, asphere |
| 10 | 38.812 | 1.28 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 12.384 | 0.33 | air | 10 in the patent, asphere |
| 12 | 5.221 | 0.687 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -62.804 | 1.14 | air | 12 in the patent, asphere |
| 14 | 11.652 | 0.559 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 2.5 | 0.35 | air | 14 in the patent, asphere |
| 16 | infinity | 0.31 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 1.075 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.029751 | -1.8162E-04 | 3.9821E-06 | 4.3797E-05 | -5.9021E-05 | 3.0971E-05 | -8.6412E-06 | 1.2208E-06 |
| 3 | 8.4472 | -2.3625E-03 | -2.1773E-04 | 5.7878E-04 | -5.0732E-04 | 2.6861E-04 | -8.7011E-05 | 1.6842E-05 |
| 4 | 0.91118 | -5.1956E-03 | 1.0766E-03 | -2.2154E-04 | 1.9645E-04 | -6.3799E-05 | 9.4276E-06 | 1.813E-07 |
| 5 | -2.5965 | -3.3346E-03 | 8.305E-04 | -2.8702E-04 | 3.1923E-04 | -1.7272E-04 | 6.0565E-05 | -1.3462E-05 |
| 6 | -3.6261 | -7.0416E-03 | -6.5878E-03 | 3.1112E-03 | -1.4226E-03 | 4.7101E-04 | -1.0269E-04 | 1.3437E-05 |
| 7 | 1839.1 | -8.1902E-04 | -8.4248E-03 | 1.3547E-03 | 1.0948E-03 | -7.5904E-04 | 2.2707E-04 | -3.7701E-05 |
| 8 | 198.98 | -1.5677E-03 | -2.4286E-03 | -1.4325E-03 | 2.2264E-03 | -1.058E-03 | 2.6829E-04 | -3.9298E-05 |
| 9 | -19.652 | -1.2642E-02 | 6.5632E-05 | 1.4317E-03 | -1.1323E-03 | 4.8364E-04 | -1.235E-04 | 1.8798E-05 |
| 10 | 61.046 | -9.9527E-03 | -5.7881E-03 | 1.0328E-02 | -1.1999E-02 | 9.9354E-03 | -5.9122E-03 | 2.5338E-03 |
| 11 | 6.304 | -1.2247E-03 | -1.9723E-02 | 1.2594E-02 | -4.9164E-03 | 1.339E-03 | -2.6386E-04 | 3.8032E-05 |
| 12 | -1.0373 | 3.2138E-02 | -2.569E-02 | 1.0591E-02 | -3.1261E-03 | 6.4553E-04 | -9.121E-05 | 8.3283E-06 |
| 13 | 167.52 | 4.0683E-02 | -1.4192E-02 | 3.0987E-03 | -5.2222E-04 | 5.8994E-05 | -2.3201E-06 | -5.2435E-07 |
| 14 | -0.57838 | -4.4217E-02 | 4.1429E-03 | 6.0721E-04 | -3.1939E-04 | 6.4321E-05 | -7.8478E-06 | 6.4019E-07 |
| 15 | -1.0019 | -5.8363E-02 | 1.2193E-02 | -2.0624E-03 | 2.6842E-04 | -2.6408E-05 | 1.9513E-06 | -1.0768E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | -6.8808E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.7652E-06 | 7.5814E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -1.566E-07 | 8.311E-09 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1.7896E-06 | -1.0403E-07 | 0 | 0 | 0 | 0 | 0 |
| 6 | -7.6623E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 3.4344E-06 | -1.3551E-07 | 0 | 0 | 0 | 0 | 0 |
| 8 | 3.1466E-06 | -1.067E-07 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1.5888E-06 | 5.7893E-08 | 0 | 0 | 0 | 0 | 0 |
| 10 | -7.8475E-04 | 1.7544E-04 | -2.8012E-05 | 3.1133E-06 | -2.2877E-07 | 9.9897E-09 | -1.9631E-10 |
| 11 | -3.9966E-06 | 3.0179E-07 | -1.5909E-08 | 5.5468E-10 | -1.148E-11 | 1.0669E-13 | 0 |
| 12 | -3.9931E-07 | -4.5362E-09 | 2.1268E-09 | -1.5176E-10 | 5.5664E-12 | -1.0805E-13 | 8.7643E-16 |
| 13 | 1.1562E-07 | -1.1916E-08 | 7.603E-10 | -3.1436E-11 | 8.2326E-13 | -1.2455E-14 | 8.3133E-17 |
| 14 | -3.6433E-08 | 1.4722E-09 | -4.2206E-11 | 8.4111E-13 | -1.1099E-14 | 8.7303E-17 | -3.1019E-19 |
| 15 | 4.4014E-09 | -1.3155E-10 | 2.815E-12 | -4.1625E-14 | 3.997E-16 | -2.2086E-18 | 5.1946E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.446 | mm | 0.0338 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.746 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -98.118 | mm | 0.785 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.014 | mm | 0.288 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.849 | mm | 0.167 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.496 | mm | 0.26 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.849 | mm | 0.0708 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.057 | mm | 0.0485 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.29 deg | 8 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element2` (calculated -99.214), `f_element3` (calculated -36.4515): the
  printed focal length of this high-dispersion element fits about 550 nm (which the patent calls the
  d line); the table's indices are d-line values.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
