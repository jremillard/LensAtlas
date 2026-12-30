# Miniature camera lens, 5 elements, 2.44 mm, f/2.289

- lens: US12158564B2/embodiment-2
- source: US12158564B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.289
- half_field_deg: 52.4
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.44 mm at f/2.289, with a half field
of 52.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.021 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.015 | 0.302 | 1.5444 / 55.95 | element 1, asphere |
| 2 | -353.138 | 0.218 | air | asphere |
| 3 | 5.141 | 0.658 | 1.5444 / 55.95 | element 2, asphere |
| 4 | -5.141 | 0.23 | air | asphere |
| 5 | -1.498 | 0.318 | 1.67 / 19.24 | element 3, asphere |
| 6 | -3.975 | 0.032 | air | asphere |
| 7 | -1.962 | 0.496 | 1.5444 / 55.95 | element 4, asphere |
| 8 | -0.971 | 0.03 | air | asphere |
| 9 | 0.843 | 0.528 | 1.5346 / 56.12 | element 5, asphere |
| 10 | 0.605 | 0.872 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.219 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -169.59 | 1.3905E-01 | -1.4753E+00 | 2.0495E+00 | 4.4141E+01 | -5.0625E+02 | 2.6377E+03 | -7.5181E+03 |
| 2 | -473350 | -3.4618E-01 | 5.2685E-01 | -9.2451E+00 | 6.893E+01 | -3.0024E+02 | 7.6868E+02 | -1.0829E+03 |
| 3 | 32.47 | -2.5094E-01 | 2.8633E-01 | -2.8678E+00 | 1.2906E+01 | -4.1096E+01 | 8.8408E+01 | -1.1346E+02 |
| 4 | -119.83 | -4.8794E-01 | 6.5201E-01 | 1.5607E+00 | -1.5148E+01 | 4.7405E+01 | -8.529E+01 | 9.2133E+01 |
| 5 | 1.0529 | -1.3294E+00 | 3.2466E+00 | 2.9309E+00 | -3.4514E+01 | 9.3711E+01 | -1.4077E+02 | 1.2691E+02 |
| 6 | -93.167 | -7.707E-01 | 1.884E+00 | -3.1921E+00 | 3.3403E+00 | -1.9267E+00 | 5.0293E-01 | -7.742E-02 |
| 7 | -50.477 | 8.1278E-01 | -1.8802E+00 | 2.9184E+00 | -3.2933E+00 | 2.5306E+00 | -1.2489E+00 | 3.6371E-01 |
| 8 | -2.7681 | 3.0124E-01 | -1.0335E-01 | -3.1038E-02 | -1.5853E-01 | 2.9458E-01 | -2.1416E-01 | 8.6985E-02 |
| 9 | -2.6419 | -1.7056E-01 | 1.6269E-01 | -1.938E-01 | 1.1359E-01 | -2.9826E-02 | 1.3682E-03 | 1.0723E-03 |
| 10 | -3.2183 | 4.9932E-02 | -1.2619E-01 | 8.9937E-02 | -3.683E-02 | 9.6599E-03 | -1.6479E-03 | 1.77E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.1185E+04 | -6.7207E+03 |
| 2 | 6.8235E+02 | -6.5973E+01 |
| 3 | 7.5808E+01 | -1.9715E+01 |
| 4 | -5.4795E+01 | 1.3678E+01 |
| 5 | -6.4244E+01 | 1.4057E+01 |
| 6 | 7.152E-02 | -2.6483E-02 |
| 7 | -5.1655E-02 | 1.8197E-03 |
| 8 | -2.0014E-02 | 2.0164E-03 |
| 9 | -2.3949E-04 | 1.6136E-05 |
| 10 | -1.0872E-05 | 2.9113E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
