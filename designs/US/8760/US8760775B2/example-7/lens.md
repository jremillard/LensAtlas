# Miniature camera lens, 5 elements, 3.72 mm, f/2.79

- lens: US8760775B2/example-7
- source: US8760775B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm
at f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1599 | 0.4253 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 11.5573 | 0.1145 | air | asphere |
| 3 | -2.8925 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -14.9979 | 0.1048 | air | asphere |
| 5 | 3.4794 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 6.8365 | 0.6012 | air | asphere |
| 7 | 19.6111 | 0.4999 | 1.633506 / 23.63 | element 4, asphere |
| 8 | 1.3300 | 0.2105 | air | asphere |
| 9 | 0.9515 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.2375 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.276518 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.29131 | -2.010249E-01 | 2.85939E+00 | -5.209293E+00 | -1.070515E+01 | 6.436911E+01 | -6.838757E+01 | -1.219076E+02 | 1.989858E+02 | 2.671915E+02 | -3.90015E+02 | -5.307924E+02 | 7.401124E+02 | 2.205278E+02 | -3.863431E+02 |
| 2 | -74.38978 | -7.596662E-02 | 4.761456E-01 | -1.729397E+00 | -2.111219E+00 | 2.083717E+01 | -1.831907E+01 | -9.154671E+01 | 1.873749E+02 | 8.407868E+00 | -1.794204E+02 | -1.612204E+02 | 4.032003E+02 | -9.936349E+01 | -7.296335E+01 |
| 3 | -92.40735 | 2.191405E-01 | -1.852364E+00 | 3.504125E+00 | 4.65582E+00 | -2.350062E+01 | 1.070769E+01 | 5.381063E+01 | -5.098569E+01 | -5.415085E+01 | 3.636535E+01 | 9.434085E+01 | -5.445885E+01 | -5.608746E+01 | 3.706316E+01 |
| 4 | 12.37596 | 3.213975E-02 | -4.236793E-01 | 4.695608E-01 | 6.365888E-01 | 5.679785E+00 | -1.710888E+01 | 5.08379E+00 | 2.56506E+01 | -2.396102E+01 | 2.612783E+01 | -5.226694E+01 | 1.600591E+01 | 4.020208E+01 | -2.693246E+01 |
| 5 | -100.99939 | -7.984034E-02 | 3.900477E-01 | -4.525381E+00 | 1.419722E+01 | -1.573323E+01 | -2.636404E+01 | 1.427098E+02 | -2.940955E+02 | 3.407008E+02 | -1.726002E+02 | -1.022431E+02 | 2.64983E+02 | -2.163759E+02 | 6.93174E+01 |
| 6 | -100.82479 | 6.157097E-02 | -6.837481E-01 | 6.529516E-01 | -1.676528E-01 | 1.338091E+00 | -5.326656E+00 | 3.971905E+00 | 4.77288E+00 | 2.772194E+00 | -3.074511E+01 | 4.10804E+01 | -2.48317E+01 | 9.791526E+00 | -2.658077E+00 |
| 7 | -74.86077 | -1.40354E-01 | -2.364643E-02 | -2.46623E+00 | 5.179346E+00 | -1.956451E+00 | -1.809132E+00 | -1.541947E+01 | 3.351944E+01 | -1.008848E+01 | -1.749397E+01 | -3.995847E+00 | 2.614531E+01 | -1.42851E+01 | 1.834485E+00 |
| 8 | -15.3041 | -1.638214E-01 | -7.67403E-01 | 6.806176E-01 | 1.149963E+00 | -2.775941E+00 | 8.933919E-01 | 2.314921E+00 | -2.031597E+00 | -3.434673E-01 | 8.424523E-01 | -1.300711E-01 | -1.118615E-02 | -7.148824E-02 | 2.741689E-02 |
| 9 | -16.57102 | 3.923576E-01 | -7.973467E-01 | -1.338065E+00 | 1.973285E+00 | 3.614574E-01 | -1.101139E+00 | 9.046331E-02 | 2.782098E-02 | 3.364308E-01 | -2.248139E-01 | -4.653631E-03 | 4.633575E-02 | -1.569757E-02 | 1.697959E-03 |
| 10 | -4.456033 | 2.704724E-01 | -1.351114E+00 | 8.324029E-01 | 5.669763E-01 | -6.082867E-01 | -8.591273E-02 | 2.157871E-01 | -4.138777E-02 | 6.788752E-04 | -1.897614E-02 | 1.193255E-02 | -1.94464E-03 | -1.84653E-04 | 5.772388E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2765 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
