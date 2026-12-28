# Miniature camera lens, 5 elements, 2.45 mm, f/2.8

- lens: US9086559B2/embodiment-6
- source: US9086559B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.45
- f_number: 2.8
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, optical imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.45 mm at f/2.8, with a half field of 42.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.445 | 0.496 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.184 | 0.145 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | 939.557 | 0.252 | 1.53 / 55.8 | element 2, asphere |
| 5 | -8.795 | 0.263 | air | asphere |
| 6 | -3.812 | 0.294 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.876 | 0.145 | air | asphere |
| 8 | -0.899 | 0.3 | 1.543 / 56.5 | element 4, asphere |
| 9 | -0.848 | 0.03 | air | asphere |
| 10 | 0.796 | 0.422 | 1.543 / 56.5 | element 5, asphere |
| 11 | 0.744 | 0.65 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.99285 | -1.1419E-02 | 7.439E-02 | -2.7391E-01 | 1.6137E-01 | 5.0319E-01 | -8.4357E-01 | 0 |
| 2 | -0.15661 | 1.049E-01 | -6.5022E-01 | 1.9882E+00 | -6.5932E+00 | 6.6491E+00 | -3.7835E+00 | 0 |
| 4 | 1 | -3.0849E-01 | 2.035E-01 | -6.7124E+00 | 1.8098E+01 | -1.4236E+01 | 7.866E+00 | 0 |
| 5 | -30.158 | -2.2632E-01 | 3.6096E-02 | -1.5438E+00 | 1.9133E-01 | -1.3776E+00 | 5.3088E-01 | 0 |
| 6 | -1.5297 | -1.904E-01 | 1.598E-01 | 2.8911E-03 | -6.4853E-01 | 2.678E-01 | -7.9556E-02 | 0 |
| 7 | -1 | -4.7016E-01 | 1.0128E+00 | -1.0695E+00 | 4.6012E-01 | -5.4674E-02 | 0 | 0 |
| 8 | -4.1674 | -3.4441E-01 | 1.2178E+00 | -1.7562E+00 | 1.459E+00 | -7.9159E-01 | 2.6974E-01 | -4.2103E-02 |
| 9 | -3.1454 | -3.6649E-01 | 6.6671E-01 | -7.7979E-01 | 6.0531E-01 | -2.6602E-01 | 5.9878E-02 | -5.4374E-03 |
| 10 | -2.0637 | -1.7194E-01 | 6.0695E-02 | -1.4436E-02 | 2.7844E-03 | -7.3737E-04 | 1.5355E-04 | -1.0794E-05 |
| 11 | -2.3214 | -1.2264E-01 | 4.0941E-02 | -9.0161E-03 | 1.0386E-03 | -6.2155E-05 | -9.5482E-06 | 1.9671E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.45 | mm | 0.0098 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.47 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.44 | mm | 0.132 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.38 | mm | 0.155 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.98 | mm | 0.0718 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.31 | mm | 0.0905 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
