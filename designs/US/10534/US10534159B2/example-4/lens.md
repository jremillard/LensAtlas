# Miniature camera lens, 5 elements, 3.94 mm, f/2.3

- lens: US10534159B2/example-4
- source: US10534159B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.3
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 3.94 mm at f/2.3, with a half field of 39 degrees.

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
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2677 | air | stop |
| 2 | 1.5238 | 0.587 | 1.544 / 55.86 | element 1, asphere |
| 3 | 18.1544 | 0.0461 | air | asphere |
| 4 | 3.8581 | 0.205 | 1.65 / 21.54 | element 2, asphere |
| 5 | 1.8245 | 0.3089 | air | asphere |
| 6 | 16.0658 | 0.3722 | 1.65 / 21.54 | element 3, asphere |
| 7 | 17.1882 | 0.2001 | air | asphere |
| 8 | -6.5231 | 0.4574 | 1.535 / 55.66 | element 4, asphere |
| 9 | -2.2054 | 0.4976 | air | asphere |
| 10 | infinity | 0.2803 | 1.65 / 21.54 | asphere |
| 11 | infinity | 0.1009 | air | asphere |
| 12 | 1.8717 | 0.4335 | 1.535 / 55.66 | element 5, asphere |
| 13 | 0.9874 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.535 / 55.66 |  |
| 15 | infinity | 0.4025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1331929 | -7.406893E-03 | 4.86986E-02 | -1.271009E-01 | 1.886037E-01 | -1.064687E-01 | 0 | 0 |
| 3 | 0 | -1.223079E-01 | 6.573795E-01 | -1.406402E+00 | 1.625268E+00 | -1.117391E+00 | 2.885026E-01 | 0 |
| 4 | 0 | -2.661013E-01 | 1.081374E+00 | -2.384345E+00 | 3.086008E+00 | -2.456565E+00 | 7.890511E-01 | 0 |
| 5 | -4.417535 | -8.921235E-02 | 5.942282E-01 | -1.189847E+00 | 1.671301E+00 | -1.383115E+00 | 4.823689E-01 | 0 |
| 6 | -55.87153 | -1.330128E-01 | -7.74422E-02 | 7.326895E-01 | -2.016916E+00 | 2.924332E+00 | -1.871009E+00 | 4.10949E-01 |
| 7 | 0 | -1.310891E-01 | 6.393981E-02 | -8.582862E-02 | 2.910997E-01 | -5.158262E-01 | 4.291705E-01 | -1.251168E-01 |
| 8 | 11.90808 | -1.140316E-02 | -1.741907E-01 | 6.356653E-01 | -7.354409E-01 | 4.31378E-01 | -1.3416E-01 | 1.743705E-02 |
| 9 | -0.03467282 | -2.210608E-02 | -5.051655E-02 | 8.090235E-02 | 1.41204E-01 | -1.880276E-01 | 7.536115E-02 | -1.035489E-02 |
| 10 | 0 | 3.011473E-01 | -7.3439E-01 | 6.084051E-01 | -2.08789E-01 | -9.347526E-03 | 2.289223E-02 | -3.895511E-03 |
| 11 | 0 | 3.587274E-01 | -8.280315E-01 | 7.610212E-01 | -3.811159E-01 | 1.055052E-01 | -1.55094E-02 | 9.154615E-04 |
| 12 | -0.8102644 | -5.803582E-01 | 3.878251E-01 | -1.57427E-01 | 4.112961E-02 | -6.624586E-03 | 5.92535E-04 | -2.241043E-05 |
| 13 | -5.5241 | -2.712977E-01 | 2.128997E-01 | -1.001997E-01 | 2.783579E-02 | -4.491767E-03 | 3.888473E-04 | -1.355423E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- With the printed numbers the picture is sharp up to a half field of about 20 degrees and not at
  the edge. The numbers agree with the text and the focal lengths of the elements fit, so an
  aspheric number is probably misprinted. No single change repairs it.
