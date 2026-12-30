# Miniature camera lens, 5 elements, 6.93 mm, f/2.44

- lens: US12253655B2/table-9
- source: US12253655B2
- example: Table 5a, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.93
- f_number: 2.44
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.93
mm at f/2.44, with a half field of 15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.609 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.911 | 1.292 | 1.54 / 56.11 | element 1, asphere |
| 2 | -7.298 | 0.161 | air | asphere |
| 3 | -36.028 | 0.344 | 1.66 / 20.38 | element 2, asphere |
| 4 | 3.566 | 0.45 | air | asphere |
| 5 | -5.315 | 0.36 | 1.54 / 56.11 | element 3, asphere |
| 6 | 12.885 | 1.805 | air | asphere |
| 7 | 7.396 | 0.5 | 1.66 / 20.38 | element 4, asphere |
| 8 | -12.325 | 0.4 | air | asphere |
| 9 | -2.627 | 0.45 | 1.54 / 56.11 | element 5, asphere |
| 10 | -8.671 | 0.365 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.808 | 3.15E-02 | -9.4E-04 | 5.05E-03 | -8.42E-03 | 9.31E-03 | -6.47E-03 | 2.72E-03 | -6.4E-04 | 6E-05 |
| 2 | -77.87 | -5.395E-02 | 1.062E-01 | -1.453E-01 | 1.612E-01 | -1.412E-01 | 9.046E-02 | -3.878E-02 | 9.81E-03 | -1.1E-03 |
| 3 | -86.08 | -9.688E-02 | 2.035E-01 | -2.729E-01 | 3.253E-01 | -3.276E-01 | 2.589E-01 | -1.423E-01 | 4.687E-02 | -6.87E-03 |
| 4 | -5.455 | -5.019E-02 | 1.654E-01 | -2.699E-01 | 6.022E-01 | -1.19E+00 | 1.732E+00 | -1.597E+00 | 8.293E-01 | -1.822E-01 |
| 5 | -20.48 | 2.534E-02 | -2.27E-03 | -1.132E-01 | 3.384E-01 | -5.631E-01 | 5.829E-01 | -3.562E-01 | 1.151E-01 | -1.509E-02 |
| 6 | -58.75 | 7.911E-02 | -2.146E-02 | -3.933E-02 | 1.125E-01 | -1.44E-01 | 1.028E-01 | -3.639E-02 | 1.11E-03 | 1.82E-03 |
| 7 | 17.51 | 1.194E-02 | -1.072E-02 | -4.892E-02 | 8.226E-02 | -7.207E-02 | 3.966E-02 | -1.405E-02 | 2.91E-03 | -2.6E-04 |
| 8 | -2.407 | 7.588E-02 | -4.397E-02 | -8.105E-02 | 1.314E-01 | -9.18E-02 | 3.856E-02 | -1.064E-02 | 1.82E-03 | -1.4E-04 |
| 9 | -0.6536 | 2.007E-01 | -2.252E-01 | 9.016E-02 | -1.925E-02 | 2.997E-02 | -2.848E-02 | 1.131E-02 | -2.04E-03 | 1.4E-04 |
| 10 | 8.785 | 1.215E-01 | -1.456E-01 | 4.735E-02 | 1.922E-02 | -2.174E-02 | 8.21E-03 | -1.67E-03 | 1.9E-04 | -1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.93 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11 the focal length is
  6.932 mm and the rays meet; with the printed ones it is 7.063 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 4.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
