# Camera lens, 6 elements, 35.218 mm, f/1.3

- lens: US12724239B2/table-5
- source: US12724239B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.218
- f_number: 1.3
- half_field_deg: 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 4 aspheric surfaces. The focal length is 35.218 mm at f/1.3, with a half field of 15.12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.6 behind surface 1, as printed in the patent.
- F-number 1.3 (focal length divided by entrance pupil diameter).
- Half field: 15.12 degrees.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.327 | 8.633 | 1.9108 / 35.26 | element 1 |
| 2 | -116.006 | 1.623 | air |  |
| 3 | 134.942 | 5.22 | 1.8061 / 40.73 | element 2, asphere |
| 4 | -131.487 | 0.19 | air | asphere |
| 5 | 49.499 | 1.5 | 1.8467 / 23.83 | element 3 |
| 6 | 15.498 | 11.925 | air |  |
| 7 | -15.629 | 5.578 | 1.8061 / 40.73 | element 4, asphere |
| 8 | -16.290 | 4.411 | air | asphere |
| 9 | 23.548 | 10.009 | 1.9108 / 35.26 | element 5 |
| 10 | 234.301 | 3.022 | air |  |
| 11 | -37.855 | 1.5 | 1.6200 / 36.35 | element 6 |
| 12 | 51.660 | 1.823 | air |  |
| 13 | infinity | 0.5 | 1.4585 / 67.82 | filter or cover glass |
| 14 | infinity | 1.280461 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 26.869 | -7.8085E-05 | 8.4246E-09 | -4.6595E-09 | 1.269E-10 | -1.9703E-12 | 1.9242E-14 | -1.1519E-16 | 3.8631E-19 | -5.5718E-22 |
| 4 | -172.849 | -1.0148E-04 | 1.1103E-07 | 2.2981E-09 | -4.833E-11 | 6.8518E-13 | -6.5998E-15 | 3.9143E-17 | -1.2737E-19 | 1.7238E-22 |
| 7 | 0.568364 | 2.0407E-05 | 9.987E-07 | -4.3079E-08 | 1.4568E-09 | -3.156E-11 | 4.4372E-13 | -3.9258E-15 | 1.9787E-17 | -4.3356E-20 |
| 8 | 0.391365 | 1.9163E-05 | 2.0382E-07 | -4.3174E-09 | 9.5681E-11 | -1.275E-12 | 1.0361E-14 | -4.9958E-17 | 1.3229E-19 | -1.5069E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.218 | mm | 0.793 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.48 deg | 9.62 | mm | 0.192 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 1.743 for the last distance. There the rays do not meet: they come together
  1.2805 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rays in the inner 85 percent of the aperture meet within 24 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
