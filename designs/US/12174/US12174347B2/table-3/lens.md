# Miniature camera lens, 6 elements, 3.08 mm, f/2.12

- lens: US12174347B2/table-3
- source: US12174347B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.08
- f_number: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.08 mm at f/2.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.2152 behind surface 1, as printed in the patent.
- F-number 2.12 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.52.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3678 | 0.363 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.8182 | 0.2625 | air | asphere |
| 3 | -11.9913 | 0.3584 | 1.55 / 56.1 | element 2, asphere |
| 4 | -2.9929 | 0.04 | air | asphere |
| 5 | -5.5573 | 0.215 | 1.68 / 19.2 | element 3, asphere |
| 6 | -32.5264 | 0.0998 | air | asphere |
| 7 | 5.6959 | 0.2215 | 1.67 / 20.4 | element 4, asphere |
| 8 | 3.7041 | 0.2909 | air | asphere |
| 9 | -2.8755 | 0.73 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.7559 | 0.2282 | air | asphere |
| 11 | 42.8537 | 0.4319 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.8750 | 0.571 | air | asphere |
| 13 | infinity | 0.2165 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.9963 | 9.9779E-02 | 3.1157E+00 | -7.7692E+01 | 1.2089E+03 | -1.2452E+04 | 8.8311E+04 | -4.4202E+05 | 1.5819E+06 | -4.0564E+06 |
| 2 | 8.6074 | -2.0836E-02 | -9.4198E-01 | 2.8618E+01 | -5.532E+02 | 6.9212E+03 | -5.8847E+04 | 3.4999E+05 | -1.4792E+06 | 4.4604E+06 |
| 3 | 47.9055 | -1.5626E-01 | 3.0029E-01 | -4.898E+00 | 3.8286E+01 | -1.962E+02 | 6.6331E+02 | -1.4833E+03 | 2.114E+03 | -1.7462E+03 |
| 4 | 0 | 1.1465E-01 | -2.9132E+00 | -1.5714E+00 | 2.3945E+02 | -2.6742E+03 | 1.7006E+04 | -7.1182E+04 | 2.0407E+05 | -4.0359E+05 |
| 5 | 0 | 3.1566E-01 | -8.1913E-01 | -4.7853E+01 | 7.5567E+02 | -6.6322E+03 | 3.9026E+04 | -1.6238E+05 | 4.8773E+05 | -1.0628E+06 |
| 6 | 90 | 2.2383E-01 | -1.4917E+00 | 7.276E+00 | -3.3163E+01 | 1.1097E+02 | -2.5112E+02 | 3.6658E+02 | -3.1571E+02 | 1.1142E+02 |
| 7 | -91.4186 | -3.8922E-01 | -3.0527E-02 | 2.6452E+00 | -1.1656E+01 | 2.7091E+01 | -3.131E+01 | 1.0511E+01 | 1.4892E+01 | -1.9333E+01 |
| 8 | 0 | -4.6731E-01 | 9.5543E-01 | -5.7465E+00 | 3.3166E+01 | -1.3425E+02 | 3.7539E+02 | -7.3986E+02 | 1.0428E+03 | -1.0524E+03 |
| 9 | 0 | -6.4794E-02 | 2.9914E-01 | -2.0353E+00 | 7.4421E+00 | -1.634E+01 | 2.2479E+01 | -1.9999E+01 | 1.1557E+01 | -4.1186E+00 |
| 10 | -1 | 4.5183E-01 | -1.0998E+00 | 2.2083E+00 | -2.8451E+00 | -4.3873E-01 | 1.18E+01 | -2.8428E+01 | 3.8689E+01 | -3.4446E+01 |
| 11 | -49.1749 | 4.4535E-02 | -5.0346E-01 | 8.9828E-01 | -8.7491E-01 | 4.8302E-01 | -1.0948E-01 | -4.0416E-02 | 4.3365E-02 | -1.7583E-02 |
| 12 | -4.4573 | -1.3133E-01 | 9.3928E-02 | -7.3377E-02 | 7.0084E-02 | -5.9055E-02 | 3.5585E-02 | -1.4911E-02 | 4.3946E-03 | -9.1847E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0486 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.545 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 3.082 mm
  and the rays meet; with the printed ones it is 3.038 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent prints the aspheric terms only up to A20, although they still grow at that power. The
  faces are right to about 0.35 mm from the axis, half of the aperture; outside of that the printed
  terms give no usable face, and the higher ones are not in the text.
