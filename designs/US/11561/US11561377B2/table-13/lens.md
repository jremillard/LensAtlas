# Miniature camera lens, 5 elements, 3.82 mm, f/1.83

- lens: US11561377B2/table-13
- source: US11561377B2
- example: Table 13, TABLE-US-00013 in text.md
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
- Stop: 0.3201 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3168 | 0.6178 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.0856 | 0.0697 | air | asphere |
| 3 | -76.2000 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.9274 | 0.3585 | air | asphere |
| 5 | -92.6000 | 0.3314 | 1.55 / 56.1 | element 3, asphere |
| 6 | 94.2000 | 0.4149 | air | asphere |
| 7 | -29.5563 | 0.6068 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6727 | 0.5313 | air | asphere |
| 9 | -2.4218 | 0.3088 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.5902 | 0.3082 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6064E-03 | 6.3233E-02 | -4.7831E-01 | 2.3037E+00 | -6.906E+00 | 1.2738E+01 | -1.4156E+01 | 8.647E+00 | -2.2538E+00 |
| 2 | 0 | -1.3968E-01 | 1.5765E-02 | 5.44E-01 | -2.0668E+00 | 4.5264E+00 | -5.6689E+00 | 2.493E+00 | 1.6976E+00 | -1.5908E+00 |
| 3 | 0 | -1.39E-01 | 3.0585E-01 | -8.3121E-02 | 1.6462E+00 | -1.2408E+01 | 3.893E+01 | -6.4441E+01 | 5.5661E+01 | -1.9729E+01 |
| 4 | 0 | -1.3809E-02 | 4.1644E-01 | -1.3381E+00 | 9.5893E+00 | -4.4375E+01 | 1.2118E+02 | -1.9244E+02 | 1.6525E+02 | -5.8738E+01 |
| 5 | 0 | -2.62E-01 | -2.0514E-01 | 2.4202E+00 | -1.7018E+01 | 6.8371E+01 | -1.6869E+02 | 2.4928E+02 | -2.0312E+02 | 7.0428E+01 |
| 6 | 0 | -2.1645E-01 | 1.2747E-02 | -3.854E-01 | 1.8957E+00 | -5.6191E+00 | 9.824E+00 | -1.0005E+01 | 5.4661E+00 | -1.2124E+00 |
| 7 | 0 | 7.7864E-03 | -1.2985E-01 | 2.7079E-01 | -4.0393E-01 | 3.826E-01 | -2.3203E-01 | 8.6897E-02 | -1.7966E-02 | 1.5499E-03 |
| 8 | -2.3448 | 6.0317E-02 | -8.8429E-02 | 9.8999E-02 | -1.195E-02 | -3.9968E-02 | 2.8375E-02 | -8.6208E-03 | 1.28E-03 | -7.6004E-05 |
| 9 | 0 | -1.2401E-01 | 1.0931E-02 | 9.8344E-02 | -7.6338E-02 | 2.9345E-02 | -6.7577E-03 | 9.5133E-04 | -7.6019E-05 | 2.6595E-06 |
| 10 | -1 | -2.2703E-01 | 1.4492E-01 | -7.2621E-02 | 2.697E-02 | -7.2243E-03 | 1.3292E-03 | -1.5931E-04 | 1.1349E-05 | -3.6762E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0611 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.669 for 1.67 / 20.4 the focal length is 3.818 mm and the rays meet; with
  the printed ones it is 3.767 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
