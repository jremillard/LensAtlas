# Wide-angle lens, 6 elements, 3.63 mm, f/2.46

- lens: US9715088B1/example-6
- source: US9715088B1
- example: Example 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.46
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.63 mm at f/2.46, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.46 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.290 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.691 | 1.832 | air | asphere |
| 3 | -10.015 | 1.723 | 1.535 / 55.8 | element 2, asphere |
| 4 | -4.293 | 0.153 | air | asphere |
| 5 | infinity | -0.08 | air | stop |
| 6 | 3.408 | 1.477 | 1.535 / 55.8 | element 3, asphere |
| 7 | -2.465 | 0.152 | air | asphere |
| 8 | -30.318 | 0.33 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.448 | 0.35 | air | asphere |
| 10 | 9.408 | 0.753 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.023 | 2.004 | air | asphere |
| 12 | -3.390 | 0.449 | 1.544 / 55.9 | element 6, asphere |
| 13 | infinity | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.7492 | -5.808E-03 | -8.1238E-04 | 9.0935E-05 | -1.9596E-06 | 0 | 0 |
| 2 | -0.78264 | 3.2856E-03 | -6.9721E-04 | -9.5594E-05 | 8.283E-05 | 0 | 0 |
| 3 | -52.35 | -1.895E-02 | 1.1658E-03 | -1.2146E-03 | 3.2382E-04 | 0 | 0 |
| 4 | -8.4672 | -1.4844E-02 | 4.5143E-03 | -3.8968E-04 | 2.3645E-04 | 0 | 0 |
| 6 | 2.1229 | -7.0633E-03 | 1.974E-03 | -4.8219E-03 | 3.0634E-03 | 0 | 0 |
| 7 | -0.39891 | 2.8042E-02 | -2.5383E-02 | 1.268E-02 | -3.8091E-03 | 0 | 0 |
| 8 | 90 | -6.3391E-02 | 4.4838E-02 | -3.7237E-02 | 1.9025E-02 | -5.7209E-03 | 7.8196E-04 |
| 9 | -12.512 | 1.2476E-03 | 1.0994E-02 | -6.664E-03 | 2.2088E-03 | -4.3328E-04 | 4.4802E-05 |
| 10 | -72.882 | -9.2357E-03 | 3.3671E-03 | -1.4129E-03 | 1.0837E-03 | -2.708E-04 | 1.6499E-05 |
| 11 | 2.4659 | 2.6413E-05 | -3.301E-03 | 2.9954E-03 | -1.432E-03 | 5.0653E-04 | -5.9141E-05 |
| 12 | 0.17041 | -1.8881E-02 | -1.9121E-03 | 2.534E-03 | -7.9559E-04 | 1.5137E-04 | -1.4345E-05 |
| 13 | -58.959 | 3.5862E-03 | -8.1695E-03 | 2.4346E-03 | -4.4291E-04 | 4.892E-05 | -2.9457E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 4.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
