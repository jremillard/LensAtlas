# Wide-angle lens, 8 elements, 1.601 mm, f/2

- lens: US11231561B2/table-4
- source: US11231561B2
- example: Table 4, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.601
- f_number: 2
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by MAXELL, LTD. from the patent "Imaging lens system and imaging device comprising
seven lenses of −−++−+− refractive powers". It has 8 elements and 12 aspheric surfaces. The focal
length is 1.601 mm at f/2, with a half field of 99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.24 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.046 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 4.361 | 2.631 | air |  |
| 3 | 15.759 | 1.3 | 1.545 / 56.2 | element 2, asphere |
| 4 | 1.854 | 1.727 | air | asphere |
| 5 | 43.262 | 2.586 | 1.661 / 20.4 | element 3, asphere |
| 6 | -5.47 | 0.48 | air | , asphere |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 0.501 | air |  |
| 9 | -24.265 | 1.819 | 1.553 / 71.7 | element 4, asphere |
| 10 | -2.522 | 0.155 | air | asphere |
| 11 | 40.846 | 1.539 | 1.661 / 20.4 | element 5, asphere |
| 12 | 2.178 | 0.02 | 1.502 / 51 | element 6, asphere |
| 13 | 2.178 | 2.951 | 1.545 / 56.2 | element 7, asphere |
| 14 | -3.95 | 0.1 | air | asphere |
| 15 | -11.43 | 0.705 | 1.545 / 56.2 | element 8, asphere |
| 16 | -67.293 | 0.1 | air | asphere |
| 17 | infinity | 0.7 | 1.517 / 64.2 |  |
| 18 | infinity | 1.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.222183E-03 | 9.48562E-05 | -1.143585E-06 | -7.335783E-09 | 0 | 0 |
| 4 | -0.576599838 | 1.859319E-03 | -1.000232E-03 | 1.643372E-05 | 0 | 0 | 0 |
| 5 | 0 | 4.747473E-03 | -3.395912E-04 | 1.442903E-04 | 0 | 0 | 0 |
| 6 | 0 | 8.022545E-03 | -2.035585E-03 | 9.170244E-04 | -1.001551E-04 | 0 | 0 |
| 9 | 0 | -8.321899E-03 | -1.895069E-03 | -2.310353E-05 | 0 | 0 | 0 |
| 10 | -0.002225356 | 4.805045E-03 | -2.964869E-04 | 6.256485E-05 | 0 | 0 | 0 |
| 11 | 0 | 2.984886E-03 | 1.962828E-04 | 0 | 0 | 0 | 0 |
| 12 | -0.2749379 | 5.901228E-03 | -2.425862E-04 | -2.972174E-04 | 0 | 0 | 0 |
| 13 | -0.2749379 | 8.901228E-03 | -2.425862E-04 | -2.972174E-04 | 0 | 0 | 0 |
| 14 | 0 | 2.351106E-02 | -4.446172E-03 | 6.401527E-04 | -2.920476E-05 | 0 | 0 |
| 15 | 0 | 1.150292E-02 | -2.314576E-03 | 5.7925E-05 | 0 | 0 | 0 |
| 16 | 0 | -1.344924E-02 | 3.982074E-03 | -9.68254E-04 | 9.633928E-05 | -3.294368E-06 | 1.569481E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.601 | mm | 0.0064 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
