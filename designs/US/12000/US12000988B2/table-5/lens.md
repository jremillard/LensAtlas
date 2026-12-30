# Miniature camera lens, 10 elements, 7.47 mm, f/1.8

- lens: US12000988B2/table-5
- source: US12000988B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 1.8
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.47 mm at f/1.8, with a half field of
38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5995 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2704 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0467 | 0.1158 | air | asphere |
| 3 | 14.9683 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 17.7916 | 0.0371 | air | asphere |
| 5 | 31.4201 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.6591 | 0.0686 | air | asphere |
| 7 | 3.9950 | 0.7153 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.5375 | 0.2951 | air | asphere |
| 9 | 7.0934 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.2320 | 0.573 | air | asphere |
| 11 | -6.7456 | 0.36 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.8806 | 0.04 | air | asphere |
| 13 | 463.7900 | 0.6679 | 1.68 / 19.2 | element 7, asphere |
| 14 | -24.3077 | 0.5507 | air | asphere |
| 15 | -20.4466 | 0.4805 | 1.67 / 20.4 | element 8, asphere |
| 16 | -17.4000 | 0.5302 | air | asphere |
| 17 | -5.0711 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.8886 | 0.3198 | air | asphere |
| 19 | -4.7899 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.3895 | 0.24 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4837 | -9.5292E-04 | -9.085E-04 | 1.9919E-04 | -8.4384E-05 | -4.2345E-05 | 3.7531E-05 | -1.1262E-05 | 1.6196E-06 | -9.1808E-08 |
| 2 | -99 | 8.5426E-03 | -2.4112E-02 | 2.9759E-02 | -2.4394E-02 | 1.3003E-02 | -4.3758E-03 | 8.8977E-04 | -9.9138E-05 | 4.6259E-06 |
| 3 | -99 | -8.3315E-03 | -2.2264E-02 | 5.1714E-02 | -5.1594E-02 | 3.0485E-02 | -1.1177E-02 | 2.4752E-03 | -3.0164E-04 | 1.5488E-05 |
| 4 | 70.2877 | 1.2456E-02 | -7.4579E-02 | 1.3894E-01 | -1.3919E-01 | 8.4369E-02 | -3.1881E-02 | 7.3494E-03 | -9.4413E-04 | 5.1631E-05 |
| 5 | 99 | 3.6418E-02 | -8.522E-02 | 1.2267E-01 | -1.1298E-01 | 6.6139E-02 | -2.4346E-02 | 5.4877E-03 | -6.9276E-04 | 3.739E-05 |
| 6 | -47.9903 | 3.2576E-02 | -5.8579E-02 | 5.6485E-02 | -3.8061E-02 | 1.8375E-02 | -5.9111E-03 | 1.2003E-03 | -1.4168E-04 | 7.4662E-06 |
| 7 | 0.9082 | 3.2883E-03 | -3.4037E-02 | 3.5109E-02 | -2.1983E-02 | 8.9218E-03 | -2.1124E-03 | 2.4058E-04 | -2.2583E-06 | -1.4353E-06 |
| 8 | 34.0759 | -1.7089E-02 | -9.6226E-06 | -2.9027E-03 | 2.6504E-03 | -1.621E-03 | 7.7803E-04 | -2.3482E-04 | 4.1649E-05 | -3.5569E-06 |
| 9 | -17.5657 | -2.7664E-02 | -8.4537E-04 | -5.2458E-03 | 8.4693E-03 | -5.7128E-03 | 2.596E-03 | -7.6171E-04 | 1.2506E-04 | -8.8718E-06 |
| 10 | -42.6639 | 3.2988E-03 | -1.2074E-02 | 6.2231E-03 | -2.3342E-03 | 2.0756E-03 | -1.256E-03 | 4.2477E-04 | -7.6529E-05 | 5.6731E-06 |
| 11 | -1.7921 | 7.0194E-03 | 9.4172E-03 | -2.8315E-03 | -5.8174E-03 | 5.8715E-03 | -2.5261E-03 | 5.6412E-04 | -6.2308E-05 | 2.5468E-06 |
| 12 | 0.3532 | -8.3699E-03 | 4.2656E-02 | -3.0663E-02 | 9.0338E-03 | 6.7284E-04 | -1.265E-03 | 3.665E-04 | -4.6692E-05 | 2.2882E-06 |
| 13 | -99 | -1.8221E-02 | 1.7401E-02 | -1.5112E-02 | 6.1031E-03 | -1.168E-03 | 6.2068E-05 | 1.6059E-05 | -3.0663E-06 | 1.6111E-07 |
| 14 | 42.7335 | 6.5268E-04 | -2.0311E-02 | 1.6212E-02 | -9.1267E-03 | 3.3285E-03 | -7.7001E-04 | 1.0956E-04 | -8.6661E-06 | 2.8865E-07 |
| 15 | -56.2219 | 7.3699E-03 | -3.4727E-02 | 1.929E-02 | -6.6973E-03 | 1.4366E-03 | -1.8066E-04 | 1.2267E-05 | -3.5369E-07 | 6.2844E-10 |
| 16 | 26.9294 | 1.8242E-02 | -3.1689E-02 | 1.5979E-02 | -4.6061E-03 | 8.3762E-04 | -9.8819E-05 | 7.4565E-06 | -3.306E-07 | 6.5681E-09 |
| 17 | 0.2755 | 2.2183E-02 | -1.9604E-02 | 6.6587E-03 | -9.2492E-04 | -4.0379E-05 | 2.8854E-05 | -3.6028E-06 | 1.9617E-07 | -4.0972E-09 |
| 18 | 1.1202 | 2.6285E-02 | -1.448E-02 | 4.0258E-03 | -7.0304E-04 | 7.4611E-05 | -4.3602E-06 | 1.0265E-07 | 1.256E-09 | -7.5282E-11 |
| 19 | -2.0978 | 1.9691E-02 | -9.0573E-03 | 2.0506E-03 | -2.598E-04 | 2.0423E-05 | -1.0246E-06 | 3.1974E-08 | -5.6519E-10 | 4.3144E-12 |
| 20 | 11.5551 | -3.0014E-03 | -1.4586E-03 | 3.9297E-04 | -4.6093E-05 | 3.0123E-06 | -1.1355E-07 | 2.3416E-09 | -2.1735E-11 | 3.5258E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.467 mm and the rays meet; with
  the printed ones it is 7.324 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
