# Miniature camera lens, 6 elements, 5.55 mm, f/1.9

- lens: US11988820B2/example-2
- source: US11988820B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 1.9
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.55 mm at f/1.9, with a half field of 42.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop |
| 2 | 2.0765 | 0.736 | 1.544 / 55.93 | element 1, asphere |
| 3 | 6.0845 | 0.1046 | air | asphere |
| 4 | 6.2508 | 0.28 | 1.671 / 19.24 | element 2, asphere |
| 5 | 3.9570 | 0.4519 | air | asphere |
| 6 | 18.7937 | 0.4196 | 1.535 / 55.69 | element 3, asphere |
| 7 | 18.5188 | 0.3822 | air | asphere |
| 8 | 4.8436 | 0.3753 | 1.639 / 23.52 | element 4, asphere |
| 9 | 4.6510 | 0.4821 | air | asphere |
| 10 | -69.4360 | 0.8397 | 1.535 / 55.69 | element 5, asphere |
| 11 | -1.9426 | 0.4778 | air | asphere |
| 12 | -11.3465 | 0.5129 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.9248 | 0.3841 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.845 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.03233871 | -1.484647E-02 | 8.355385E-02 | -2.547963E-01 | 4.590966E-01 | -5.131648E-01 | 3.577434E-01 | -1.515697E-01 | 3.567442E-02 | -3.582816E-03 |
| 3 | 0.7606351 | -5.18662E-02 | 1.7394E-02 | 6.09884E-03 | 1.762212E-02 | -6.722885E-02 | 8.153966E-02 | -5.08537E-02 | 1.643241E-02 | -2.185003E-03 |
| 4 | 5.90879 | -7.48912E-02 | 5.172956E-02 | -4.673531E-03 | 4.251395E-02 | -1.23515E-01 | 1.437943E-01 | -8.758874E-02 | 2.803084E-02 | -3.749564E-03 |
| 5 | 0 | -2.452849E-02 | 2.412961E-02 | -1.867043E-02 | 2.304269E-01 | -5.913814E-01 | 7.412284E-01 | -5.117322E-01 | 1.874788E-01 | -2.844761E-02 |
| 6 | 0 | -3.49441E-02 | -6.433055E-02 | 2.060416E-01 | -3.717962E-01 | 3.882758E-01 | -2.397268E-01 | 8.331836E-02 | -1.451456E-02 | 1.091005E-03 |
| 7 | 0 | -6.649977E-02 | 7.246798E-02 | -1.6539E-01 | 2.520674E-01 | -2.528821E-01 | 1.594535E-01 | -6.041682E-02 | 1.239756E-02 | -1.017247E-03 |
| 8 | -1.553611 | -5.523255E-02 | -3.57003E-02 | 8.545009E-02 | -8.499485E-02 | 4.772762E-02 | -1.568296E-02 | 2.748534E-03 | -1.929927E-04 | -4.66422E-07 |
| 9 | -1.586773 | -4.043741E-02 | -4.305544E-02 | 6.850446E-02 | -5.470318E-02 | 2.687104E-02 | -8.358567E-03 | 1.594069E-03 | -1.686053E-04 | 7.524603E-06 |
| 10 | 0 | 2.635228E-02 | -3.874174E-02 | 2.129591E-02 | -8.301484E-03 | 2.12467E-03 | -3.304355E-04 | 2.993341E-05 | -1.449735E-06 | 2.888183E-08 |
| 11 | -6.364539 | -9.962407E-03 | 3.372505E-03 | -4.844856E-03 | 3.01409E-03 | -8.400046E-04 | 1.261751E-04 | -1.071197E-05 | 4.872424E-07 | -9.284368E-09 |
| 12 | 5.185613 | -6.333588E-02 | 9.713245E-03 | 1.200233E-03 | -4.919723E-04 | 6.16929E-05 | -3.965909E-06 | 1.325502E-07 | -1.833075E-09 | 0 |
| 13 | -8.047554 | -4.719555E-02 | 1.375987E-02 | -3.006842E-03 | 4.703956E-04 | -5.262E-05 | 4.053971E-06 | -2.013425E-07 | 5.757646E-09 | -7.169899E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 5.16 mm.
