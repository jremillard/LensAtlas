# Miniature camera lens, 7 elements, 4.25 mm, f/1.85

- lens: US12099256B2/table-15
- source: US12099256B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.25
- f_number: 1.85
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device including seven lenses of ++−−+−−, +−+−+−−,++−++−−,++−−++− OR ++−−+−+
refractive powers". It has 7 elements and 14 aspheric surfaces. The focal length is 4.25 mm at
f/1.85, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 566 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.279 | air | stop in the patent, stop |
| 2 | 2.264 | 0.473 | 1.544 / 56.114 | 1 in the patent, element 1, asphere |
| 3 | 5.387 | 0.214 | air | 2 in the patent, asphere |
| 4 | 10.867 | 0.516 | 1.535 / 55.79 | 3 in the patent, element 2, asphere |
| 5 | -6.274 | 0.09 | air | 4 in the patent, asphere |
| 6 | -6.128 | 0.232 | 1.671 / 20.39 | 5 in the patent, element 3, asphere |
| 7 | -10.126 | 0.219 | air | 6 in the patent, asphere |
| 8 | 12.781 | 0.379 | 1.671 / 20.39 | 7 in the patent, element 4, asphere |
| 9 | 4.989 | 0.323 | air | 8 in the patent, asphere |
| 10 | -15.881 | 1 | 1.585 / 30.62 | 9 in the patent, element 5, asphere |
| 11 | -1.738 | 0.083 | air | 10 in the patent, asphere |
| 12 | -5.539 | 0.465 | 1.667 / 20.74 | 11 in the patent, element 6, asphere |
| 13 | 17.701 | 0.268 | air | 12 in the patent, asphere |
| 14 | 1.807 | 0.517 | 1.534 / 55.77 | 13 in the patent, element 7, asphere |
| 15 | 1.04 | 0.534 | air | 14 in the patent, asphere |
| 16 | infinity | 0.297 | 1.517 / 64.167 | 15 in the patent |
| 17 | infinity | 0.298 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.46362 | -3.7612E-03 | -2.4704E-02 | 2.1672E-01 | -8.2779E-01 | 1.6905E+00 | -2.0128E+00 | 1.397E+00 |
| 3 | 17.837 | -1.2876E-02 | -1.0205E-01 | 4.8857E-01 | -1.4159E+00 | 2.5234E+00 | -2.8088E+00 | 1.8892E+00 |
| 4 | 70.675 | -2.796E-02 | 1.535E-03 | 8.8199E-02 | -3.9944E-01 | 8.6097E-01 | -1.0393E+00 | 7.1596E-01 |
| 5 | 7.1502 | -2.1138E-02 | -1.4978E-01 | 7.6861E-01 | -2.2149E+00 | 3.885E+00 | -4.2161E+00 | 2.7629E+00 |
| 6 | -0.063777 | 1.121E-03 | -3.2111E-02 | 2.8456E-01 | -1.1058E+00 | 2.2841E+00 | -2.7067E+00 | 1.8509E+00 |
| 7 | 0.2604 | -2.3648E-03 | -1.6366E-03 | 1.2351E-01 | -5.4384E-01 | 1.0913E+00 | -1.2064E+00 | 7.5867E-01 |
| 8 | 89.113 | -7.7492E-02 | -4.3249E-02 | 2.7455E-01 | -7.538E-01 | 1.1182E+00 | -9.7123E-01 | 4.9032E-01 |
| 9 | 2.7521 | -9.4832E-02 | 1.4911E-01 | -2.3008E-01 | 2.3891E-01 | -1.671E-01 | 7.7894E-02 | -2.3424E-02 |
| 10 | 33.702 | -8.336E-02 | 7.71E-02 | 6.5333E-02 | -2.359E-01 | 2.7787E-01 | -1.8359E-01 | 7.1963E-02 |
| 11 | -3.407 | -8.0711E-02 | 1.5398E-01 | -1.8541E-01 | 1.3389E-01 | -6.2968E-02 | 1.9817E-02 | -3.9499E-03 |
| 12 | -12.251 | 1.2131E-01 | -2.9677E-02 | -5.929E-02 | 5.6557E-02 | -2.6798E-02 | 7.9746E-03 | -1.505E-03 |
| 13 | 14.528 | 1.5031E-01 | -1.1024E-01 | 3.9271E-02 | -8.6773E-03 | 1.206E-03 | -1.0583E-04 | 6.0787E-06 |
| 14 | -10.19 | -6.0268E-02 | 1.948E-03 | 5.2434E-03 | -2.0053E-03 | 3.5232E-04 | -2.9696E-05 | 7.5925E-07 |
| 15 | -4.2237 | -5.8135E-02 | 1.53E-02 | -1.8964E-03 | -5.6938E-04 | 2.7551E-04 | -4.7604E-05 | 4.1965E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.2491E-01 | 8.2536E-02 |
| 3 | -7.0115E-01 | 1.0994E-01 |
| 4 | -2.6361E-01 | 4.0605E-02 |
| 5 | -1.0024E+00 | 1.5487E-01 |
| 6 | -6.7988E-01 | 1.0392E-01 |
| 7 | -2.548E-01 | 3.5545E-02 |
| 8 | -1.3207E-01 | 1.4556E-02 |
| 9 | 4.0821E-03 | -2.9368E-04 |
| 10 | -1.5742E-02 | 1.486E-03 |
| 11 | 4.3524E-04 | -1.9239E-05 |
| 12 | 1.6421E-04 | -7.8415E-06 |
| 13 | -2.4376E-07 | 5.7863E-09 |
| 14 | 4.1193E-08 | -2.1488E-09 |
| 15 | -1.8823E-07 | 3.4081E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.79 | mm | 0.0543 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.49 | mm | 0.0599 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.48 | mm | 0.188 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.33 | mm | 0.0986 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.22 | mm | 0.0498 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 4 | mm | 0.08 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces, object distance.
- The object distance is the printed one, counted to the stop plane, which lies 0.279 mm behind the
  vertex of the first lens. Image height 4.0 mm follows from the printed FNO/ImgH = 0.463. Reference
  wavelength is 555 nm.
- **Doubtful value** `f_element3` (calculated -23.6827): printed -23.48 against -23.6827 from the
  printed indices; apparently computed at the 555 nm reference wavelength while the indices look
  like d-line values.
- **Doubtful value** `f_element4` (calculated -12.4386): printed -12.33 against -12.4386 from the
  printed indices; apparently computed at the 555 nm reference wavelength while the indices look
  like d-line values.
- **Doubtful value** `f_element6` (calculated -6.27486): printed -6.22 against -6.27486 from the
  printed indices; apparently computed at the 555 nm reference wavelength while the indices look
  like d-line values.
