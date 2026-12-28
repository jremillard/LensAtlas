# Telephoto lens, 6 elements, 28 mm, f/3.2

- lens: US11391928B2/embodiment-4
- source: US11391928B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3.2
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3.2, with a half field of 10.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.672 | 2.386 | 1.544 / 56 | element 1, asphere |
| 2 | -22.398 | 0.23 | air | asphere |
| 3 | -65.733 | 0.897 | 1.679 / 18.4 | element 2, asphere |
| 4 | -133.595 | 0.08 | air | asphere |
| 5 | -28.799 | 0.55 | 1.566 / 37.4 | element 3, asphere |
| 6 | 8.686 | 0.978 | air | asphere |
| 7 | -14.104 | 0.577 | 1.544 / 56 | element 4, asphere |
| 8 | -22.383 | 0.118 | air | asphere |
| 9 | -6.415 | 0.677 | 1.686 / 18.4 | element 5, asphere |
| 10 | -7.165 | -0.08 | air | asphere |
| 11 | infinity | 0.25 | air | stop |
| 12 | 2.948 | 0.787 | 1.544 / 56 | element 6, asphere |
| 13 | 3.413 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 8.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22808 | 1.9152E-04 | -4.2275E-05 | 3.8156E-06 | -1.7035E-07 | 3.8045E-09 | -2.9604E-11 | 0 |
| 2 | 0.016785 | 5.4874E-04 | 6.6033E-05 | -1.242E-06 | -2.4724E-07 | 2.1419E-08 | -5.356E-10 | 0 |
| 3 | -90 | -3.4602E-03 | 7.132E-04 | -7.5401E-05 | 4.6006E-06 | -1.4297E-07 | 1.6811E-09 | 0 |
| 4 | -90 | -4.8215E-03 | 1.4857E-03 | -2.0386E-04 | 1.5548E-05 | -5.8879E-07 | 8.4465E-09 | 0 |
| 5 | 32.163 | 2.4336E-04 | 7.1474E-04 | -1.0704E-04 | 8.129E-06 | -2.3708E-07 | -1.4392E-09 | 1.1963E-10 |
| 6 | 1.0472 | -7.5977E-04 | -8.7599E-06 | 1.3679E-06 | -5.2589E-08 | -1.177E-08 | 5.1181E-10 | 0 |
| 7 | -17.06 | 1.2281E-03 | -5.4754E-05 | -1.4198E-06 | 2.6143E-07 | 2.1716E-08 | -8.1961E-10 | 0 |
| 8 | 20.785 | 4.0846E-04 | 1.5018E-04 | -2.221E-05 | 3.7143E-06 | -3.5446E-07 | 2.1479E-08 | -5.6434E-10 |
| 9 | -30.505 | 3.5251E-03 | -4.459E-04 | 7.6323E-05 | -7.2828E-06 | 4.4572E-07 | -1.3579E-08 | 1.1429E-10 |
| 10 | -28.554 | 2.8773E-03 | -5.6755E-04 | 1.2191E-04 | -1.4747E-05 | 1.1106E-06 | -4.5359E-08 | 8.0587E-10 |
| 12 | -4.4377 | 4.4153E-03 | -1.3533E-03 | 1.7065E-04 | -1.5801E-05 | 9.3426E-07 | -2.9962E-08 | 3.8374E-10 |
| 13 | -6.7506 | 7.2112E-03 | -1.8412E-03 | 2.3388E-04 | -2.1594E-05 | 1.3211E-06 | -4.6255E-08 | 6.8791E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.81 | mm | 0.0865 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -191.55 | mm | 1.53 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.73 | mm | 0.0938 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -71.9 | mm | 0.575 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -141.25 | mm | 1.13 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 24.96 | mm | 0.2 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.9 deg | 5.42 | mm | 0.108 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
