# Miniature camera lens, 5 elements, 3.45 mm, f/1.9

- lens: US10996437B2/embodiment-5
- source: US10996437B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 1.9
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.45 mm at f/1.9, with a half field
of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1911 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8511 | 0.5694 | 1.546 / 56.11 | element 1, asphere |
| 2 | -16.1318 | 0.0536 | air | asphere |
| 3 | 5.6131 | 0.3 | 1.666 / 20.37 | element 2, asphere |
| 4 | 2.0151 | 0.2309 | air | asphere |
| 5 | 8.8643 | 0.4873 | 1.546 / 56.11 | element 3, asphere |
| 6 | -13.8626 | 0.4502 | air | asphere |
| 7 | -6.7646 | 0.7403 | 1.536 / 55.77 | element 4, asphere |
| 8 | -0.8559 | 0.0647 | air | asphere |
| 9 | 23.3588 | 0.4428 | 1.546 / 56.11 | element 5, asphere |
| 10 | 0.7688 | 0.6599 | air | asphere |
| 11 | infinity | 0.2069 | 1.517 / 64.17 |  |
| 12 | infinity | 0.2941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5395 | 1.6473E-02 | 1.285E-01 | -1.1214E+00 | 4.9872E+00 | -1.4036E+01 | 2.4637E+01 | -2.6239E+01 |
| 2 | -49.0069 | -1.393E-01 | 6.1923E-01 | -1.9367E+00 | 4.0248E+00 | -5.9817E+00 | 5.8633E+00 | -3.4409E+00 |
| 3 | 17.6127 | -2.0231E-01 | 1.0066E+00 | -3.7282E+00 | 1.205E+01 | -3.1061E+01 | 5.6797E+01 | -6.7212E+01 |
| 4 | 0.5415 | -1.1226E-01 | 3.5972E-02 | 2.4902E+00 | -1.5948E+01 | 5.5115E+01 | -1.1665E+02 | 1.502E+02 |
| 5 | 70.799 | -1.7567E-01 | 5.1448E-01 | -4.0675E+00 | 2.0382E+01 | -6.4753E+01 | 1.293E+02 | -1.5758E+02 |
| 6 | -39.7518 | -7.3347E-02 | -2.7507E-01 | 1.3827E+00 | -4.8018E+00 | 1.0373E+01 | -1.4218E+01 | 1.199E+01 |
| 7 | 14.1585 | 4.5552E-02 | -2.4408E-01 | 6.2416E-01 | -1.3858E+00 | 1.9999E+00 | -1.7946E+00 | 9.6016E-01 |
| 8 | -4.4138 | -2.8461E-02 | -2.1072E-01 | 5.321E-01 | -7.4258E-01 | 6.45E-01 | -3.3634E-01 | 1.0226E-01 |
| 9 | -32.5104 | -2.649E-01 | 1.2756E-01 | -5.0523E-02 | 3.8172E-02 | -2.1257E-02 | 6.6639E-03 | -1.1824E-03 |
| 10 | -5.7084 | -1.464E-01 | 1.0368E-01 | -5.9086E-02 | 2.445E-02 | -7.1084E-03 | 1.3904E-03 | -1.7334E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5481E+01 | -3.8825E+00 |
| 2 | 1.0636E+00 | -1.5447E-01 |
| 3 | 4.5704E+01 | -1.3535E+01 |
| 4 | -1.0783E+02 | 3.3062E+01 |
| 5 | 1.0712E+02 | -3.093E+01 |
| 6 | -5.6882E+00 | 1.1727E+00 |
| 7 | -2.7938E-01 | 3.4109E-02 |
| 8 | -1.6784E-02 | 1.154E-03 |
| 9 | 1.125E-04 | -4.4945E-06 |
| 10 | 1.245E-05 | -3.9195E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.88 | mm | 0.039 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 9.98 | mm | 0.0798 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.75 | mm | 0.014 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.47 | mm | 0.0118 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
