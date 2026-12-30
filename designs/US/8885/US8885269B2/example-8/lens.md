# Miniature camera lens, 5 elements, 3.2 mm, f/1.95

- lens: US8885269B2/example-8
- source: US8885269B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.2 mm
at f/1.95.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.18 behind surface 1, as printed in the patent.
- F-number 1.95 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6566 | 0.5429 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 5.2718 | 0.2253 | air | asphere |
| 3 | 5.5522 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 2.4746 | 0.1876 | air | asphere |
| 5 | 3.5818 | 0.4337 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 3.3710 | 0.174 | air | asphere |
| 7 | 4.8550 | 0.6945 | 1.533914 / 55.89 | element 4, asphere |
| 8 | -1.2781 | 0.214 | air | asphere |
| 9 | 3.1909 | 0.4252 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 0.8354 | 0.5247 | air | asphere |
| 11 | infinity | 0.11 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.408486 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.464539 | -4.758199E-02 | 3.84154E-01 | -1.54552E+00 | 1.932628E+00 | 3.801484E+00 | -1.48664E+01 | 1.723353E+01 | -1.391748E+01 | 2.400635E+01 | -2.643375E+01 | 7.356121E+00 | -8.644737E+00 | 2.253806E+01 | -1.19776E+01 |
| 2 | 7.319879 | -5.581435E-02 | 2.386275E-01 | -7.841293E-01 | -6.977734E-01 | 6.601763E+00 | -1.067429E+01 | 2.226452E+00 | 5.971572E+00 | 2.249749E+00 | 5.909066E-01 | -3.166254E+01 | 4.685118E+01 | -2.627494E+01 | 5.229894E+00 |
| 3 | -41.23935 | 1.863572E-02 | -5.246365E-01 | 2.549359E+00 | -9.757626E+00 | 1.937784E+01 | -1.479354E+01 | -9.16502E+00 | 1.281933E+01 | 2.11697E+01 | -3.352315E+01 | 1.13338E+01 | -1.190137E+01 | 2.268503E+01 | -1.046881E+01 |
| 4 | -14.45785 | -1.061035E-02 | -1.675133E-01 | 8.655912E-01 | -2.421004E+00 | 3.183416E+00 | -1.141649E+00 | 5.450139E-01 | -7.661197E+00 | 1.261933E+01 | -1.796204E+00 | -1.087703E+01 | 8.20613E+00 | -7.087568E-01 | -6.638547E-01 |
| 5 | -4.826581 | -4.869543E-02 | 3.160243E-02 | -6.039007E-01 | 8.839463E-01 | 1.231919E+00 | -3.665309E+00 | 1.139417E+00 | 3.029848E+00 | -1.525175E+00 | -1.839187E+00 | 1.519032E+00 | -5.816808E-01 | 6.492108E-01 | -3.017526E-01 |
| 6 | -92.58203 | 3.447048E-02 | -3.202334E-01 | 1.089281E+00 | -3.111828E+00 | 4.479258E+00 | -3.048557E+00 | 2.390997E+00 | -5.953845E+00 | 7.393788E+00 | -3.110346E+00 | 1.354039E-01 | -9.541798E-01 | 1.232116E+00 | -3.663487E-01 |
| 7 | -5.546853 | 5.020045E-03 | -1.620384E-01 | 1.945834E-01 | -3.654403E-01 | 7.828323E-01 | -9.337193E-01 | 7.151202E-01 | -4.784799E-01 | 1.667267E-01 | 5.869336E-02 | -6.30996E-02 | 2.53858E-02 | -1.149565E-02 | 2.674294E-03 |
| 8 | -5.198571 | -2.879053E-02 | -2.139481E-01 | 3.171986E-01 | -3.100586E-02 | -2.148859E-01 | 2.522698E-01 | 4.42706E-03 | -2.105921E-01 | 1.675954E-01 | -8.572445E-02 | 4.877627E-02 | -2.059923E-02 | 3.983599E-03 | -1.840481E-04 |
| 9 | -39.177 | 1.954424E-02 | -7.521001E-01 | 5.032388E-01 | 7.4979E-01 | -1.070847E+00 | 1.490646E-01 | 3.620385E-01 | -1.445923E-01 | 3.70943E-03 | -2.721586E-02 | 1.642477E-02 | 3.470656E-03 | -3.455159E-03 | 5.269217E-04 |
| 10 | -5.604649 | 1.173537E-01 | -5.137729E-01 | 4.536884E-01 | -8.090179E-02 | -4.206901E-02 | -8.114489E-02 | 1.074496E-01 | -2.50356E-02 | -2.233274E-02 | 1.917256E-02 | -7.501788E-03 | 1.919338E-03 | -3.113568E-04 | 2.288542E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.0128 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.6087 for the last distance. There the rays do not meet: they come together
  0.4085 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- A10 of surface 4 is printed as -7.561197E+00. With -7.661197E+00, one digit different, the blur
  over the field falls from 60 to about 1 micrometer, so that value is used here.
