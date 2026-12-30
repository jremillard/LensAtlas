# Miniature camera lens, 5 elements, 3.2 mm, f/1.95

- lens: US8885269B2/example-5
- source: US8885269B2
- example: Example 5, TABLE-US-00005 in text.md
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
| 1 | 1.6244 | 0.5495 | 1.533914 / 55.89 | element 1, asphere |
| 2 | 4.8707 | 0.2234 | air | asphere |
| 3 | 5.2299 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 2.4802 | 0.194 | air | asphere |
| 5 | 3.8698 | 0.4337 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 3.1263 | 0.1608 | air | asphere |
| 7 | 4.0067 | 0.7275 | 1.533914 / 55.89 | element 4, asphere |
| 8 | -0.9617 | 0.1724 | air | asphere |
| 9 | -9.7162 | 0.4281 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 0.9668 | 0.5247 | air | asphere |
| 11 | infinity | 0.11 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.429466 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.386387 | -6.457833E-02 | 4.821356E-01 | -1.718082E+00 | 1.734358E+00 | 4.214306E+00 | -1.102765E+01 | 1.368431E+00 | 1.565168E+01 | -1.395436E+01 | 1.54272E+01 | -2.87204E+01 | 7.928188E+00 | 2.230789E+01 | -1.381972E+01 |
| 2 | 3.588716 | -6.803729E-02 | 3.225744E-01 | -9.289882E-01 | -2.228074E+00 | 1.884227E+01 | -5.705141E+01 | 1.134952E+02 | -1.690793E+02 | 1.627435E+02 | -2.799958E+01 | -1.556444E+02 | 2.042095E+02 | -1.088136E+02 | 2.199825E+01 |
| 3 | -44.22011 | 2.891318E-02 | -6.090606E-01 | 3.052842E+00 | -1.212492E+01 | 2.760156E+01 | -3.509303E+01 | 1.742545E+01 | 7.366352E+00 | -1.451128E+01 | 1.898899E+01 | -2.043438E+01 | -3.416457E+00 | 2.14824E+01 | -1.014697E+01 |
| 4 | -14.08578 | -2.961487E-03 | -2.245496E-01 | 1.235228E+00 | -3.743952E+00 | 5.526469E+00 | -2.432803E+00 | -2.155623E+00 | -1.569893E+00 | 8.514541E+00 | -6.851859E+00 | 2.231879E+00 | -6.466235E+00 | 7.349081E+00 | -2.442955E+00 |
| 5 | -5.143224 | -3.893483E-02 | -4.966641E-02 | -4.035351E-01 | 1.18367E+00 | -4.980911E-01 | -1.716987E+00 | 1.937701E+00 | 1.13176E-01 | -5.292612E-01 | -5.532162E-02 | -9.227178E-01 | 1.485446E+00 | -6.345505E-01 | 5.369213E-02 |
| 6 | -78.94206 | 2.512699E-02 | -3.591691E-01 | 9.295737E-01 | -1.843525E+00 | 1.117643E+00 | 2.439834E+00 | -4.771273E+00 | 2.042221E+00 | 7.413582E-02 | 1.944219E+00 | -2.4865E+00 | 1.71139E-01 | 8.393405E-01 | -2.942106E-01 |
| 7 | -6.569642 | 2.254917E-02 | -3.3095E-01 | 2.740731E-01 | 2.0114E-01 | -3.810638E-01 | 8.391856E-02 | 7.967757E-02 | 5.539075E-02 | -1.840841E-01 | 6.915224E-02 | 1.225485E-02 | 6.236963E-02 | -6.843105E-02 | 1.73064E-02 |
| 8 | -4.522487 | 2.633236E-02 | -2.37279E-01 | 2.333719E-01 | 2.593124E-01 | -9.50321E-01 | 1.507864E+00 | -1.223185E+00 | 3.227248E-01 | 2.623413E-01 | -3.061973E-01 | 1.567133E-01 | -4.959468E-02 | 9.516284E-03 | -8.358873E-04 |
| 9 | -26.32047 | 6.115955E-02 | -4.49923E-01 | 4.055112E-01 | 6.97859E-02 | -1.920139E-01 | -2.166409E-01 | 3.384509E-01 | -4.893265E-02 | -8.679099E-02 | 3.526845E-02 | -4.07146E-03 | 3.657348E-03 | -2.013286E-03 | 2.85255E-04 |
| 10 | -7.096793 | 1.217545E-01 | -4.307528E-01 | 4.343132E-01 | -2.287921E-01 | 4.823879E-02 | 5.31654E-02 | -1.164915E-01 | 1.07876E-01 | -4.341334E-02 | -3.609262E-03 | 1.147373E-02 | -5.087963E-03 | 1.043373E-03 | -8.762424E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.0128 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.6087 for the last distance. There the rays do not meet: they come together
  0.4295 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. The page image is needed.
