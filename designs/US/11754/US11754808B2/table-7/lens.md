# Miniature camera lens, 8 elements, 6.87 mm, f/2

- lens: US11754808B2/table-7
- source: US11754808B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.87
- f_number: 2
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 8
elements and 16 aspheric surfaces. The focal length is 6.87 mm at f/2, with a half field of 36.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.645 | air |  |
| 2 | 2.755 | 0.722 | 1.5445 / 56.4 | element 1, asphere |
| 3 | 12.008 | 0.033 | air | asphere |
| 4 | 3.323 | 0.376 | 1.6707 / 19.2 | element 2, asphere |
| 5 | 2.272 | 0.21 | air | asphere |
| 6 | 6.682 | 0.678 | 1.5445 / 56.4 | element 3, asphere |
| 7 | 86.149 | 0.555 | air | asphere |
| 8 | -11.824 | 0.294 | 1.5445 / 56.4 | element 4, asphere |
| 9 | -22.001 | 0.32 | air | asphere |
| 10 | -11.583 | 0.326 | 1.6707 / 19.2 | element 5, asphere |
| 11 | -139.637 | 0.353 | air | asphere |
| 12 | -11.532 | 0.559 | 1.6142 / 25.6 | element 6, asphere |
| 13 | -14.437 | 0.03 | air | asphere |
| 14 | 2.415 | 0.56 | 1.5348 / 55.7 | element 7, asphere |
| 15 | 4.704 | 0.674 | air | asphere |
| 16 | 5.673 | 0.701 | 1.5348 / 55.7 | element 8, asphere |
| 17 | 2.379 | 0.974 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 | filter or cover glass |
| 19 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.5374 | 1.294E-02 | -1.686E-02 | 2.797E-02 | -2.681E-02 | 1.61E-02 | -5.909E-03 | 1.242E-03 | -1.241E-04 | 2.776E-06 |
| 3 | 0 | 3.34E-02 | -8.024E-02 | 1.486E-01 | -1.701E-01 | 1.274E-01 | -6.2E-02 | 1.886E-02 | -3.248E-03 | 2.4E-04 |
| 4 | -1.167 | 4.776E-03 | -8.629E-02 | 1.655E-01 | -1.931E-01 | 1.471E-01 | -7.271E-02 | 2.246E-02 | -3.931E-03 | 2.969E-04 |
| 5 | -1.894 | -1.023E-02 | 1.07E-02 | -4.505E-02 | 9.134E-02 | -1.001E-01 | 6.511E-02 | -2.507E-02 | 5.284E-03 | -4.695E-04 |
| 6 | 0 | 2.727E-02 | -3.508E-02 | 8.738E-02 | -1.218E-01 | 1.073E-01 | -6.003E-02 | 2.075E-02 | -4.055E-03 | 3.447E-04 |
| 7 | 0 | 2.214E-03 | 1.315E-02 | -2.608E-02 | 3.721E-02 | -3.27E-02 | 1.769E-02 | -5.551E-03 | 8.785E-04 | -4.674E-05 |
| 8 | 0 | -6.407E-02 | 8.217E-02 | -1.664E-01 | 1.941E-01 | -1.472E-01 | 7.108E-02 | -2.083E-02 | 3.346E-03 | -2.235E-04 |
| 9 | 0 | -4.943E-02 | -4.383E-03 | 5.733E-02 | -1.114E-01 | 1.086E-01 | -6.295E-02 | 2.198E-02 | -4.246E-03 | 3.476E-04 |
| 10 | 0 | -1.538E-01 | 1.755E-01 | -2.075E-01 | 1.759E-01 | -1.021E-01 | 3.901E-02 | -9.336E-03 | 1.291E-03 | -8.158E-05 |
| 11 | 0 | -1.294E-01 | 1.133E-01 | -9.324E-02 | 4.872E-02 | -1.549E-02 | 2.705E-03 | -1.486E-04 | -2.18E-05 | 2.749E-06 |
| 12 | 0 | 2.282E-02 | 2.559E-02 | -3.259E-02 | 1.737E-02 | -5.881E-03 | 1.308E-03 | -1.843E-04 | 1.477E-05 | -5.044E-07 |
| 13 | 0 | -1.284E-02 | 2.131E-02 | -7.359E-03 | 3.122E-04 | 3.783E-04 | -1.106E-04 | 1.447E-05 | -9.516E-07 | 2.547E-08 |
| 14 | -2.759 | -2.262E-02 | 5.172E-03 | -5.306E-03 | 2.048E-03 | -4.224E-04 | 4.947E-05 | -3.203E-06 | 1.041E-07 | -1.271E-09 |
| 15 | 0 | 1.615E-02 | -1.46E-02 | 2.115E-03 | 9.085E-05 | -8.368E-05 | 1.325E-05 | -1.006E-06 | 3.83E-08 | -5.84E-10 |
| 16 | -0.3463 | -1.079E-01 | 3.551E-02 | -7.633E-03 | 1.042E-03 | -8.978E-05 | 4.886E-06 | -1.636E-07 | 3.084E-09 | -2.504E-11 |
| 17 | -8.507 | -5.35E-02 | 1.495E-02 | -3.24E-03 | 4.807E-04 | -4.658E-05 | 2.851E-06 | -1.061E-07 | 2.188E-09 | -1.903E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.87 | mm | 0.0275 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 5.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
