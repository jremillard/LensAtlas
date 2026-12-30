# Miniature camera lens, 5 elements, 3.82 mm, f/1.83

- lens: US11561377B2/table-11
- source: US11561377B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.82
- f_number: 1.83
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/1.83, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3202 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3233 | 0.6154 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.0762 | 0.0648 | air | asphere |
| 3 | 43.9220 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.8941 | 0.3651 | air | asphere |
| 5 | -92.6000 | 0.3608 | 1.55 / 56.1 | element 3, asphere |
| 6 | 94.2000 | 0.4109 | air | asphere |
| 7 | -28.9382 | 0.5871 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6445 | 0.5271 | air | asphere |
| 9 | -2.4228 | 0.3062 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.5489 | 0.3092 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.4472E-04 | 3.9617E-02 | -3.0616E-01 | 1.6233E+00 | -5.3208E+00 | 1.0577E+01 | -1.2518E+01 | 8.0721E+00 | -2.2044E+00 |
| 2 | 0 | -1.4273E-01 | -3.2185E-03 | 9.4742E-01 | -4.3121E+00 | 1.1868E+01 | -2.0576E+01 | 2.0838E+01 | -1.0806E+01 | 2.013E+00 |
| 3 | 0 | -1.4991E-01 | 2.66E-01 | 3.0324E-01 | -1.9007E-01 | -7.1951E+00 | 2.9967E+01 | -5.5504E+01 | 5.1048E+01 | -1.8866E+01 |
| 4 | 0 | -2.4634E-02 | 4.9752E-01 | -2.4942E+00 | 1.7725E+01 | -7.8787E+01 | 2.1101E+02 | -3.3379E+02 | 2.8818E+02 | -1.0421E+02 |
| 5 | 0 | -2.3018E-01 | -2.4415E-01 | 2.3412E+00 | -1.4397E+01 | 5.2948E+01 | -1.2253E+02 | 1.725E+02 | -1.3521E+02 | 4.546E+01 |
| 6 | 0 | -1.961E-01 | 3.3477E-02 | -4.9087E-01 | 2.0853E+00 | -5.454E+00 | 8.6579E+00 | -8.1547E+00 | 4.1862E+00 | -8.8598E-01 |
| 7 | 0 | 5.9581E-03 | -1.0941E-01 | 1.8499E-01 | -2.4227E-01 | 2.0513E-01 | -1.1643E-01 | 4.3503E-02 | -9.3119E-03 | 8.3919E-04 |
| 8 | -2.0796 | 7.1309E-02 | -9.4691E-02 | 8.4113E-02 | 1.6856E-02 | -6.3125E-02 | 3.8879E-02 | -1.1404E-02 | 1.6817E-03 | -1.0041E-04 |
| 9 | 0 | -1.0681E-01 | -3.0995E-02 | 1.4276E-01 | -1.0232E-01 | 3.8518E-02 | -8.769E-03 | 1.2202E-03 | -9.6144E-05 | 3.307E-06 |
| 10 | -1 | -2.2463E-01 | 1.3678E-01 | -6.5852E-02 | 2.4107E-02 | -6.5365E-03 | 1.2386E-03 | -1.542E-04 | 1.1415E-05 | -3.8157E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.061 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.669 for 1.67 / 20.4 the focal length is 3.818 mm and the rays meet; with
  the printed ones it is 3.767 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
