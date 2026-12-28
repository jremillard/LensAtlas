# Miniature camera lens, 5 elements, 3.82 mm, f/2.48

- lens: US11914222B2/example-5
- source: US11914222B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.82
- f_number: 2.48
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.48, with a half field
of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 391.5783 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2393 | air | stop in the patent, stop |
| 2 | 1.4002 | 0.4447 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.3729 | 0.1571 | air | 2 in the patent, asphere |
| 4 | 7.8623 | 0.2 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 3.0259 | 0.4822 | air | 4 in the patent, asphere |
| 6 | -65.5335 | 0.2029 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 17.003 | 0.262 | air | 6 in the patent, asphere |
| 8 | 98.2409 | 0.9422 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -1.9027 | 0.5975 | air | 8 in the patent, asphere |
| 10 | 3.9463 | 0.4335 | 1.54 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | 1.0684 | 0.4031 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2164 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3084 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2422 | 2.4144E-02 | 1.037E-01 | -7.4757E-01 | 4.4791E+00 | -1.6492E+01 | 3.8411E+01 | -5.4139E+01 |
| 3 | 56.299 | -4.5268E-02 | 7.4807E-02 | -7.1602E-01 | 5.6451E+00 | -2.6045E+01 | 7.1538E+01 | -1.1529E+02 |
| 4 | -90 | -6.6831E-02 | 1.6263E-01 | -6.5451E-01 | 5.3163E+00 | -2.5338E+01 | 6.9999E+01 | -1.1207E+02 |
| 5 | 3.8759 | -7.1419E-02 | 3.2049E-01 | -1.6251E+00 | 9.3303E+00 | -3.3697E+01 | 7.5523E+01 | -1.0154E+02 |
| 6 | 1.7444 | -3.1093E-01 | 1.3082E-01 | -5.92E-01 | 2.8795E+00 | -8.7865E+00 | 1.5777E+01 | -1.5848E+01 |
| 7 | -45.5633 | -3.0494E-01 | 1.3556E-01 | -2.3552E-01 | 7.8402E-01 | -1.7256E+00 | 2.288E+00 | -1.6278E+00 |
| 8 | 90 | -5.3419E-02 | -8.9458E-03 | 3.7463E-02 | 2.0358E-02 | -5.1279E-02 | 3.2599E-02 | -1.0232E-02 |
| 9 | -6.5354 | -1.2659E-01 | 1.3569E-01 | -1.316E-01 | 1.1483E-01 | -6.1779E-02 | 1.9614E-02 | -3.648E-03 |
| 10 | -90 | -3.4653E-01 | 2.3347E-01 | -9.4258E-02 | 2.6598E-02 | -5.2527E-03 | 7.0416E-04 | -6.0749E-05 |
| 11 | -6.0818 | -1.4129E-01 | 8.6601E-02 | -3.6876E-02 | 1.0905E-02 | -2.2454E-03 | 3.1344E-04 | -2.8183E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.2123E+01 | -1.3753E+01 |
| 3 | 1.0087E+02 | -3.7033E+01 |
| 4 | 9.6485E+01 | -3.4528E+01 |
| 5 | 7.4932E+01 | -2.3205E+01 |
| 6 | 8.4207E+00 | -1.893E+00 |
| 7 | 5.7234E-01 | -7.8544E-02 |
| 8 | 1.6414E-03 | -1.079E-04 |
| 9 | 3.7002E-04 | -1.5867E-05 |
| 10 | 3.0365E-06 | -6.6798E-08 |
| 11 | 1.4699E-06 | -3.3661E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.24 | mm | 0.162 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.88 | mm | 0.023 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.8 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, focal length, object distance.
- **Doubtful value** `f` (calculated 3.76519): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `f_element1` (calculated 3.16231): 3.19 vs 3.162; index printed rounded to
  1.55.
