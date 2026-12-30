# Miniature camera lens, 5 elements, 7.48 mm, f/2.44

- lens: US12253655B2/table-3
- source: US12253655B2
- example: Table 2a, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.44
- half_field_deg: 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.48
mm at f/2.44, with a half field of 15.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.723 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.822 | 0.984 | 1.54 / 56.11 | element 1, asphere |
| 2 | -115.688 | 0.137 | air | asphere |
| 3 | 3.556 | 0.24 | 1.66 / 20.38 | element 2, asphere |
| 4 | 1.779 | 2.024 | air | asphere |
| 5 | -1.712 | 0.26 | 1.54 / 56.11 | element 3, asphere |
| 6 | -1.803 | 0.605 | air | asphere |
| 7 | -1.757 | 0.527 | 1.66 / 20.38 | element 4, asphere |
| 8 | -1.331 | 0.164 | air | asphere |
| 9 | -1.160 | 0.639 | 1.54 / 56.11 | element 5, asphere |
| 10 | -2.904 | 0.365 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.757 | 3.289E-02 | -1.39E-03 | 5.2E-04 | 9.95E-03 | -1.949E-02 | 1.862E-02 | -9.97E-03 | 2.85E-03 | -3.4E-04 |
| 2 | 49.58 | -8.83E-02 | 1.962E-01 | -2.367E-01 | 1.942E-01 | -1.163E-01 | 5.004E-02 | -1.443E-02 | 2.45E-03 | -1.9E-04 |
| 3 | -20.94 | -1.338E-01 | 3.086E-01 | -3.06E-01 | 1.515E-01 | -3.769E-02 | 2.209E-02 | -2.281E-02 | 1.016E-02 | -1.57E-03 |
| 4 | -2.631 | -6.285E-02 | 2.463E-01 | -2.784E-01 | 3.201E-01 | -4.175E-01 | 3.815E-01 | -1.299E-01 | -3.522E-02 | 2.604E-02 |
| 5 | -24.24 | -2.5E-01 | 1.509E+00 | -4.157E+00 | 7.618E+00 | -9.462E+00 | 7.743E+00 | -4.006E+00 | 1.197E+00 | -1.59E-01 |
| 6 | -24.64 | -6.927E-02 | 1.092E+00 | -2.64E+00 | 4.017E+00 | -3.935E+00 | 2.392E+00 | -8.588E-01 | 1.687E-01 | -1.504E-02 |
| 7 | -15.56 | 9.229E-02 | -3.215E-01 | 6.382E-01 | -9.447E-01 | 9.44E-01 | -5.83E-01 | 2.094E-01 | -3.964E-02 | 3.02E-03 |
| 8 | -4.22 | 4.821E-01 | -1.424E+00 | 2.144E+00 | -2.091E+00 | 1.358E+00 | -5.723E-01 | 1.486E-01 | -2.141E-02 | 1.3E-03 |
| 9 | -1.889 | 6.154E-01 | -1.822E+00 | 2.723E+00 | -2.458E+00 | 1.428E+00 | -5.373E-01 | 1.268E-01 | -1.709E-02 | 1E-03 |
| 10 | -0.61 | 3.557E-02 | -9.998E-02 | 6.779E-02 | 3.331E-02 | -7.047E-02 | 4.176E-02 | -1.246E-02 | 1.91E-03 | -1.2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11 the focal length is
  7.495 mm and the rays meet; with the printed ones it is 7.649 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 5.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
