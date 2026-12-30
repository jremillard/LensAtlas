# Miniature camera lens, 10 elements, 7.49 mm, f/1.8

- lens: US12000988B2/table-11
- source: US12000988B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.49 mm at f/1.8, with a half field of
38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6276 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2241 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.8352 | 0.1423 | air | asphere |
| 3 | 17.0000 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 15.0000 | 0.0231 | air | asphere |
| 5 | 23.1572 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.6423 | 0.0872 | air | asphere |
| 7 | 4.0223 | 0.6804 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.1825 | 0.2935 | air | asphere |
| 9 | 6.9165 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.2284 | 0.595 | air | asphere |
| 11 | -6.4511 | 0.3705 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.7056 | 0.04 | air | asphere |
| 13 | -150.0000 | 0.6591 | 1.68 / 19.2 | element 7, asphere |
| 14 | -26.9918 | 0.4721 | air | asphere |
| 15 | -24.3724 | 0.4884 | 1.67 / 20.4 | element 8, asphere |
| 16 | -17.4778 | 0.6122 | air | asphere |
| 17 | -5.0412 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.3957 | 0.2852 | air | asphere |
| 19 | -4.6077 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.0714 | 0.2425 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3884 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4228 | -8.5635E-04 | -2.5494E-04 | -6.9191E-04 | 6.9524E-04 | -4.5076E-04 | 1.6975E-04 | -3.7366E-05 | 4.4873E-06 | -2.2579E-07 |
| 2 | -99 | 5.8343E-03 | -1.694E-02 | 1.9188E-02 | -1.4209E-02 | 6.811E-03 | -2.0605E-03 | 3.7349E-04 | -3.6086E-05 | 1.3691E-06 |
| 3 | -99 | -1.203E-02 | -1.9261E-02 | 4.4627E-02 | -4.1793E-02 | 2.3215E-02 | -8.107E-03 | 1.7331E-03 | -2.0586E-04 | 1.0349E-05 |
| 4 | 52.7508 | 1.7657E-02 | -1.0538E-01 | 1.8348E-01 | -1.7415E-01 | 1.0094E-01 | -3.645E-02 | 8.0107E-03 | -9.8121E-04 | 5.1289E-05 |
| 5 | 99 | 4.1361E-02 | -1.0509E-01 | 1.5208E-01 | -1.3728E-01 | 7.8183E-02 | -2.7712E-02 | 5.9493E-03 | -7.1021E-04 | 3.6164E-05 |
| 6 | -54.3729 | 2.0254E-02 | -2.2884E-02 | 5.2608E-03 | 5.9573E-03 | -5.9805E-03 | 2.858E-03 | -7.8136E-04 | 1.1291E-04 | -6.6739E-06 |
| 7 | 0.8709 | -1.0459E-02 | -3.2961E-03 | -5.1781E-03 | 1.0499E-02 | -7.9874E-03 | 3.6641E-03 | -1.0046E-03 | 1.5016E-04 | -9.4719E-06 |
| 8 | 32.5712 | -1.7728E-02 | -1.7236E-03 | 2.4202E-03 | -4.9335E-03 | 4.8004E-03 | -2.4212E-03 | 7.0461E-04 | -1.0891E-04 | 6.4755E-06 |
| 9 | -15.162 | -2.7036E-02 | -9.1401E-04 | -3.8588E-03 | 5.9496E-03 | -3.6058E-03 | 1.6631E-03 | -5.4895E-04 | 1.04E-04 | -8.5589E-06 |
| 10 | -38.9182 | 2.5185E-03 | -1.0239E-02 | 5.5582E-03 | -2.9791E-03 | 2.9474E-03 | -1.7053E-03 | 5.4179E-04 | -9.1906E-05 | 6.4938E-06 |
| 11 | -0.4918 | 6.8119E-03 | 6.4364E-03 | 1.7087E-03 | -1.0322E-02 | 8.5421E-03 | -3.4378E-03 | 7.4245E-04 | -8.0867E-05 | 3.3436E-06 |
| 12 | 0.5702 | -7.5883E-03 | 3.9393E-02 | -2.5348E-02 | 3.3793E-03 | 3.8891E-03 | -2.2749E-03 | 5.4441E-04 | -6.3194E-05 | 2.9154E-06 |
| 13 | 52.1964 | -2.0131E-02 | 1.6935E-02 | -1.2671E-02 | 3.3981E-03 | 3.095E-04 | -3.8131E-04 | 9.065E-05 | -9.6716E-06 | 4.0103E-07 |
| 14 | 68.4337 | -1.1914E-03 | -2.3992E-02 | 1.9645E-02 | -1.0881E-02 | 3.9147E-03 | -8.9233E-04 | 1.2461E-04 | -9.6581E-06 | 3.1555E-07 |
| 15 | -99 | 1.5345E-02 | -4.0921E-02 | 2.2582E-02 | -8.1967E-03 | 1.9759E-03 | -3.079E-04 | 2.9943E-05 | -1.6603E-06 | 4.0324E-08 |
| 16 | 25.9027 | 2.651E-02 | -3.3936E-02 | 1.6209E-02 | -4.5351E-03 | 7.9861E-04 | -9.0613E-05 | 6.5358E-06 | -2.7612E-07 | 5.2286E-09 |
| 17 | 0.3523 | 2.41E-02 | -2.2513E-02 | 7.8328E-03 | -1.1171E-03 | -3.7562E-05 | 3.2032E-05 | -4.0278E-06 | 2.1862E-07 | -4.5357E-09 |
| 18 | 1.1887 | 3.0345E-02 | -1.9237E-02 | 5.9732E-03 | -1.123E-03 | 1.2802E-04 | -8.4847E-06 | 2.9125E-07 | -3.3706E-09 | -2.9609E-11 |
| 19 | -2.2506 | 2.2683E-02 | -9.69E-03 | 2.1007E-03 | -2.6178E-04 | 2.0523E-05 | -1.0335E-06 | 3.2425E-08 | -5.7564E-10 | 4.4015E-12 |
| 20 | 11.4339 | -4.0459E-03 | -3.0945E-04 | 6.2195E-05 | 1.1604E-06 | -9.5841E-07 | 9.2064E-08 | -4.1109E-09 | 9.0731E-11 | -7.9966E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.154 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.495 mm and the rays meet; with
  the printed ones it is 7.348 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 10 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
