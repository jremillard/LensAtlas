# Wide-angle lens, 6 elements, 2.71 mm, f/2.48

- lens: US9715088B1/example-8
- source: US9715088B1
- example: Example 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.48
- half_field_deg: 76.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.71 mm at f/2.48, with a half field of 76.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.48 (focal length divided by entrance pupil diameter).
- Half field: 76.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.990 | 0.969 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.117 | 2.008 | air | asphere |
| 3 | -8.933 | 1.378 | 1.639 / 23.3 | element 2, asphere |
| 4 | -12.707 | 0.1 | air | asphere |
| 5 | 2.257 | 1.106 | 1.544 / 55.9 | element 3, asphere |
| 6 | -2.749 | -0.079 | air | asphere |
| 7 | infinity | 0.366 | air | stop |
| 8 | 10.204 | 0.48 | 1.660 / 20.4 | element 4, asphere |
| 9 | 2.680 | 0.481 | air | asphere |
| 10 | 14.014 | 0.94 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.317 | 1.066 | air | asphere |
| 12 | -2.961 | 0.877 | 1.639 / 23.3 | element 6, asphere |
| 13 | -6.485 | 0.25 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0588 | -8.8434E-04 | -1.5726E-03 | 1.1048E-04 | 3.7551E-07 | -1.837E-07 | 0 | 0 |
| 2 | -0.81257 | 1.4975E-02 | -4.2952E-03 | 1.6034E-03 | -4.4529E-04 | 2.5238E-06 | 0 | 0 |
| 3 | -46.198 | -1.9759E-02 | 5.4733E-03 | -3.1337E-03 | 9.6903E-04 | -8.9426E-05 | 0 | 0 |
| 4 | -14.948 | -2.1492E-02 | 2.6173E-02 | -8.5159E-03 | -1.2224E-04 | 1.3053E-03 | 0 | 0 |
| 5 | -0.54531 | -2.1103E-02 | 4.7372E-02 | -4.6904E-02 | 2.7012E-02 | -6.0121E-03 | 0 | 0 |
| 6 | -1.0335 | 1.9215E-02 | -3.7339E-02 | 4.5299E-02 | -2.5749E-02 | 5.2185E-03 | 0 | 0 |
| 8 | -90 | -4.087E-02 | 2.9183E-02 | -4.6473E-02 | 1.7584E-02 | -2.4297E-04 | -9.0607E-20 | 6.4995E-08 |
| 9 | -11.422 | 1.9842E-02 | -4.7811E-04 | -8.4828E-03 | 7.2875E-03 | -2.7748E-03 | 5.4299E-04 | -7.6831E-09 |
| 10 | 45.602 | -1.5516E-02 | 1.0807E-02 | -2.8079E-03 | 4.9193E-04 | -9.4089E-05 | -1.0342E-19 | 0 |
| 11 | -0.51371 | 4.7904E-03 | 3.1473E-03 | -8.1411E-04 | 5.4626E-04 | -1.2208E-04 | 1.434E-06 | 0 |
| 12 | 0.36804 | -1.682E-02 | 3.5491E-03 | 6.1363E-04 | -2.1887E-04 | 3.7078E-05 | -2.4888E-06 | 0 |
| 13 | -3.8244 | -3.5957E-03 | -1.0185E-03 | 9.6735E-05 | 1.0464E-05 | -3.038E-06 | 2.6933E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
