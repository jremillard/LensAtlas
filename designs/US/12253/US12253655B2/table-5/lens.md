# Miniature camera lens, 5 elements, 7.49 mm, f/2.46

- lens: US12253655B2/table-5
- source: US12253655B2
- example: Table 3a, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 2.46
- half_field_deg: 15.095
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.49
mm at f/2.46, with a half field of 15.095 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.75 behind surface 1, as printed in the patent.
- F-number 2.46 (focal length divided by entrance pupil diameter).
- Half field: 15.095 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.780 | 1.044 | 1.54 / 56.11 | element 1, asphere |
| 2 | -24.116 | 0.102 | air | asphere |
| 3 | 13.560 | 0.241 | 1.66 / 20.38 | element 2, asphere |
| 4 | 3.032 | 1.59 | air | asphere |
| 5 | -7.066 | 0.261 | 1.54 / 56.11 | element 3, asphere |
| 6 | 3.171 | 0.57 | air | asphere |
| 7 | 9.979 | 0.464 | 1.66 / 20.38 | element 4, asphere |
| 8 | -39.074 | 0.657 | air | asphere |
| 9 | -3.237 | 0.652 | 1.54 / 56.11 | element 5, asphere |
| 10 | -2.936 | 0.365 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.698 | 3.391E-02 | -5.5E-04 | 5.26E-03 | -6.63E-03 | 4.68E-03 | -1.39E-03 | -2.8E-04 | 2.9E-04 | -6E-05 |
| 2 | -97.03 | -9.938E-02 | 2.625E-01 | -4.028E-01 | 4.254E-01 | -3.16E-01 | 1.616E-01 | -5.406E-02 | 1.061E-02 | -9.3E-04 |
| 3 | -24.48 | -1.503E-01 | 4.271E-01 | -6.716E-01 | 7.275E-01 | -5.529E-01 | 2.949E-01 | -1.063E-01 | 2.343E-02 | -2.37E-03 |
| 4 | -2.977 | -4.358E-02 | 2.542E-01 | -5.028E-01 | 9.245E-01 | -1.458E+00 | 1.72E+00 | -1.312E+00 | 5.635E-01 | -1.027E-01 |
| 5 | 34.88 | -6.92E-02 | 3.791E-02 | 2.522E-01 | -1.291E+00 | 3.045E+00 | -4.286E+00 | 3.581E+00 | -1.63E+00 | 3.089E-01 |
| 6 | -24.66 | 3.58E-02 | -1.971E-02 | 1.832E-01 | -4.926E-01 | 7.635E-01 | -7.464E-01 | 4.504E-01 | -1.529E-01 | 2.216E-02 |
| 7 | -95 | -3.794E-02 | -1.725E-01 | 4.42E-01 | -7.85E-01 | 9.121E-01 | -6.942E-01 | 3.393E-01 | -9.532E-02 | 1.15E-02 |
| 8 | 55.5 | -1.017E-02 | -1.946E-01 | 3.857E-01 | -5.255E-01 | 4.673E-01 | -2.69E-01 | 9.751E-02 | -1.996E-02 | 1.73E-03 |
| 9 | -0.377 | 9.687E-02 | -2.298E-01 | 3.387E-01 | -3.138E-01 | 1.796E-01 | -6.25E-02 | 1.285E-02 | -1.43E-03 | 7E-05 |
| 10 | -0.1802 | 6.085E-02 | -1.541E-01 | 1.824E-01 | -1.311E-01 | 5.862E-02 | -1.626E-02 | 2.67E-03 | -2.2E-04 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.127 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11, 1.661 for 1.66 / 20.38
  the focal length is 7.488 mm and the rays meet; with the printed ones it is 7.606 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 7.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
