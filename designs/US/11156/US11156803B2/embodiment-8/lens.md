# Miniature camera lens, 6 elements, 3.16 mm, f/2.03

- lens: US11156803B2/embodiment-8
- source: US11156803B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.16
- f_number: 2.03
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.16 mm at f/2.03, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 380 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.193 | 0.503 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.276 | 0.055 | air | asphere |
| 4 | 11.304 | 0.213 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.494 | 0.159 | air | asphere |
| 6 | infinity | 0.059 | air |  |
| 7 | 5.132 | 0.287 | 1.544 / 56 | element 3, asphere |
| 8 | 9.303 | 0.241 | air | asphere |
| 9 | 19.575 | 0.269 | 1.566 / 37.4 | element 4, asphere |
| 10 | 3.818 | 0.195 | air | asphere |
| 11 | 1.428 | 0.442 | 1.544 / 56 | element 5, asphere |
| 12 | 11.013 | 0.5 | air | asphere |
| 13 | -1.349 | 0.34 | 1.534 / 55.9 | element 6, asphere |
| 14 | 14.278 | 0.15 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.118 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.72128 | -5.3073E-02 | -1.1364E-01 | 4.8552E-01 | -2.0669E+00 | 3.4082E+00 | -2.4834E+00 | 0 |
| 3 | -9.7719 | -2.5748E-01 | 3.5462E-01 | 1.1458E-01 | -7.5292E-01 | 3.8165E-02 | 3.4426E-01 | 0 |
| 4 | 6.2607 | -3.3764E-01 | 9.5334E-01 | -6.7982E-01 | -3.4603E-01 | 5.7889E-01 | 0 | 0 |
| 5 | -23.542 | -6.3789E-02 | 6.0385E-01 | 3.5519E-01 | -3.367E+00 | 6.0158E+00 | -2.885E+00 | 0 |
| 7 | 4.5406 | -2.7397E-01 | 4.2928E-02 | -6.3594E-02 | 3.4743E-02 | -1.4969E+00 | 2.4849E+00 | 0 |
| 8 | 46.72 | -1.7711E-01 | -8.2431E-01 | 6.6076E+00 | -2.9563E+01 | 7.4231E+01 | -1.0713E+02 | 8.2588E+01 |
| 9 | 0 | -4.6104E-01 | 1.0609E+00 | -2.1299E+00 | 2.9424E+00 | -2.9593E+00 | 1.821E+00 | -4.6578E-01 |
| 10 | -2.5195 | -8.7756E-01 | 1.6267E+00 | -2.2716E+00 | 2.3133E+00 | -1.4794E+00 | 5.4101E-01 | -1.0028E-01 |
| 11 | -7.0306 | -2.4521E-01 | 1.1201E-01 | -9.2664E-02 | 1.7112E-01 | -2.6688E-01 | 2.1809E-01 | -9.1556E-02 |
| 12 | 0 | 3.2732E-02 | -3.0365E-01 | 5.2184E-01 | -4.9384E-01 | 2.8305E-01 | -1.0099E-01 | 2.1931E-02 |
| 13 | -4.0113 | -3.2106E-01 | 4.132E-01 | -2.3392E-01 | 7.4621E-02 | -1.3535E-02 | 1.1783E-03 | 4.7703E-06 |
| 14 | 12.994 | -2.0305E-01 | 2.1929E-01 | -1.4239E-01 | 5.6085E-02 | -1.4657E-02 | 2.6394E-03 | -3.1498E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.5885E+01 | 0 |
| 9 | 0 | 0 |
| 10 | 6.8274E-03 | 0 |
| 11 | 1.9085E-02 | -1.5751E-03 |
| 12 | -2.6534E-03 | 1.3718E-04 |
| 13 | -9.0268E-06 | 5.0036E-07 |
| 14 | 2.2079E-05 | -6.7805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.54 | mm | 0.164 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.43 | mm | 0.0674 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
