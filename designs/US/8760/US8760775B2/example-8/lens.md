# Miniature camera lens, 5 elements, 3.72 mm, f/2.79

- lens: US8760775B2/example-8
- source: US8760775B2
- example: Example 8, TABLE-US-00008 in text.md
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
| 1 | 1.1697 | 0.4418 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 14.1588 | 0.0999 | air | asphere |
| 3 | -4.2168 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 43.4268 | 0.1489 | air | asphere |
| 5 | 5.1280 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 10.6100 | 0.5533 | air | asphere |
| 7 | 20.4465 | 0.5 | 1.633506 / 23.63 | element 4, asphere |
| 8 | 1.3336 | 0.1227 | air | asphere |
| 9 | 0.9896 | 0.4502 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.2960 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.303481 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.29298 | -1.691171E-01 | 2.511506E+00 | -3.555549E+00 | -1.681275E+01 | 8.742735E+01 | -1.326004E+02 | -5.247392E+01 | 3.378927E+02 | -2.929798E+02 | 3.835202E+02 | -1.089109E+03 | 1.031921E+03 | 4.88498E+01 | -3.244603E+02 |
| 2 | -74.38975 | -9.817065E-02 | 4.993268E-01 | -1.326233E+00 | -6.446679E+00 | 3.718106E+01 | -4.948886E+01 | -6.89185E+01 | 2.271706E+02 | -1.174084E+02 | -7.999527E+01 | -4.773473E+01 | 1.080452E+02 | 1.234629E+02 | -1.311778E+02 |
| 3 | -92.40753 | 1.557326E-01 | -1.316728E+00 | 3.352201E+00 | -2.531643E+00 | -1.171311E+00 | -1.023201E+01 | 3.438297E+01 | 1.027583E+01 | -1.223755E+02 | 1.095659E+02 | 5.16976E+01 | -1.265922E+02 | 6.987249E+01 | -1.565488E+01 |
| 4 | 12.37596 | 3.169476E-02 | -3.202359E-01 | 3.845925E-01 | 3.745745E-01 | 2.793346E+00 | -5.462055E+00 | -8.603456E+00 | 2.180813E+01 | 1.387956E+01 | -4.375306E+01 | 8.487431E+00 | -4.663022E+00 | 4.778534E+01 | -3.413676E+01 |
| 5 | -100.99943 | -3.729098E-02 | 2.093771E-02 | -2.951615E+00 | 1.016378E+01 | -8.248252E+00 | -3.532242E+01 | 1.027535E+02 | -6.809635E+01 | -7.499386E+01 | 5.728066E+01 | 1.644798E+02 | -2.143605E+02 | 5.606476E+01 | 1.343935E+01 |
| 6 | -100.82478 | 6.38203E-02 | -6.897413E-01 | 7.305159E-01 | 1.197027E-01 | -5.774987E-01 | -3.862048E+00 | 8.716055E+00 | -1.008508E+00 | -8.204278E+00 | -3.757106E-01 | 9.08839E+00 | -2.552009E+00 | -2.166376E+00 | 6.918403E-01 |
| 7 | -74.86119 | -1.464893E-01 | 9.031079E-03 | -1.122002E+00 | 2.361511E+00 | -9.969995E-01 | -5.39963E+00 | 6.113081E+00 | 4.374705E+00 | -9.936204E+00 | 6.932777E+00 | -1.270705E+01 | 1.610731E+01 | -7.333895E+00 | 8.757862E-01 |
| 8 | -15.31328 | -5.168957E-01 | -1.065433E-01 | 1.044626E+00 | -4.974989E-01 | -1.977479E+00 | 1.716226E+00 | 1.914953E+00 | -2.286005E+00 | -1.033721E+00 | 2.058561E+00 | -7.467356E-01 | 1.099134E-01 | -8.575535E-02 | 3.053327E-02 |
| 9 | -16.52642 | -1.606535E-01 | -8.684307E-01 | 1.444579E+00 | -3.716448E+00 | 8.353244E+00 | -9.5579E+00 | 5.215779E+00 | -2.560806E-01 | -1.673113E+00 | 1.312318E+00 | -5.321459E-01 | 1.24323E-01 | -1.507318E-02 | 6.532766E-04 |
| 10 | -4.444538 | 3.577416E-03 | -1.104742E+00 | 1.310844E+00 | -6.70498E-02 | -6.497987E-01 | 1.140978E-01 | 3.457807E-01 | -1.781496E-01 | -2.753342E-02 | 2.954872E-02 | -2.913918E-05 | -4.114287E-04 | -1.19863E-03 | 3.026145E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.3035 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
