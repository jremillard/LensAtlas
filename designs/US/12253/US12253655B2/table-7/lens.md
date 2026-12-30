# Miniature camera lens, 5 elements, 7.48 mm, f/2.51

- lens: US12253655B2/table-7
- source: US12253655B2
- example: Table 4a, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.51
- half_field_deg: 15.265
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.48
mm at f/2.51, with a half field of 15.265 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.705 behind surface 1, as printed in the patent.
- F-number 2.51 (focal length divided by entrance pupil diameter).
- Half field: 15.265 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.793 | 0.867 | 1.54 / 56.11 | element 1, asphere |
| 2 | 4.205 | 0.1 | air | asphere |
| 3 | 1270.618 | 0.305 | 1.66 / 20.38 | element 2, asphere |
| 4 | -32.600 | 1.553 | air | asphere |
| 5 | -7.213 | 0.301 | 1.54 / 56.11 | element 3, asphere |
| 6 | 7.208 | 1.255 | air | asphere |
| 7 | -4.696 | 0.49 | 1.66 / 20.38 | element 4, asphere |
| 8 | -3.307 | 0.344 | air | asphere |
| 9 | -1.941 | 0.364 | 1.54 / 56.11 | element 5, asphere |
| 10 | -3.558 | 0.365 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.702 | 2.781E-02 | -1.26E-03 | 4.796E-02 | -1.119E-01 | 1.395E-01 | -1.031E-01 | 4.497E-02 | -1.068E-02 | 1.05E-03 |
| 2 | -84.12 | -1.168E-01 | 8.764E-02 | 3.123E-01 | -8.534E-01 | 9.842E-01 | -6.416E-01 | 2.456E-01 | -5.171E-02 | 4.65E-03 |
| 3 | -99 | -2.469E-01 | 5.368E-01 | -3.684E-01 | -2.338E-01 | 6.724E-01 | -5.872E-01 | 2.685E-01 | -6.485E-02 | 6.57E-03 |
| 4 | 36.6 | -2.261E-02 | 2.823E-01 | -3.144E-01 | 1.658E-01 | -7.549E-02 | 1.716E-01 | -2.154E-01 | 1.137E-01 | -2.192E-02 |
| 5 | -90.85 | 1.717E-01 | -5.063E-02 | -4.839E-01 | 1.888E+00 | -4.1E+00 | 5.311E+00 | -4.038E+00 | 1.656E+00 | -2.822E-01 |
| 6 | 37.57 | 2.226E-01 | 7.084E-02 | -1.097E+00 | 3.82E+00 | -8.027E+00 | 1.036E+01 | -7.982E+00 | 3.364E+00 | -5.961E-01 |
| 7 | 1.01 | 2.791E-02 | -1.437E-02 | -1.549E-01 | 3.92E-01 | -4.793E-01 | 3.291E-01 | -1.271E-01 | 2.573E-02 | -2.13E-03 |
| 8 | -2.561 | 8.999E-02 | -1.908E-01 | 1.572E-01 | -6.744E-02 | 1.408E-02 | -8.55E-03 | 8.12E-03 | -2.88E-03 | 3.3E-04 |
| 9 | -1.339 | 2.359E-01 | -4.815E-01 | 4.882E-01 | -2.548E-01 | 4.089E-02 | 2.696E-02 | -1.689E-02 | 3.75E-03 | -3.1E-04 |
| 10 | 0.4264 | 9.684E-02 | -1.981E-01 | 1.425E-01 | -1.206E-02 | -5.044E-02 | 3.765E-02 | -1.273E-02 | 2.16E-03 | -1.5E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.5458 for 1.54 / 56.11, 1.6665 for 1.66 /
  20.38 the focal length is 7.486 mm and the rays meet; with the printed ones it is 7.647 mm. These
  finer indices are calculated from the printed focal lengths of the single lenses.
- Rays in the inner 75 percent of the aperture meet within 2.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
