# Camera lens, 9 elements, 22.71 mm, f/2.46

- lens: US10739557B2/example-4
- source: US10739557B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.71
- f_number: 2.46
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 22.71 mm at f/2.46, with a half field of 32.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.50346 | 1.2 | 1.48749 / 70.24 | element 1 |
| 2 | 9.96183 | 6.611 | air |  |
| 3 | 14.68479 | 3.84 | 1.816 / 46.62 | element 2 |
| 4 | -18.48788 | 0.9 | 1.5927 / 35.31 | element 3 |
| 5 | -971.96239 | 3.086 | air |  |
| 6 | infinity | 2.021 | air | stop |
| 7 | -15.88887 | 0.9 | 1.72825 / 28.46 | element 4 |
| 8 | 21.96464 | 2.026 | 1.62092 / 60.35 | element 5 |
| 9 | -80.20908 | 0.5 | air |  |
| 10 | 72.45287 | 2.603 | 1.6935 / 53.2 | element 6, asphere |
| 11 | -13.59296 | 3.58 | air | asphere |
| 12 | -5.55554 | 1.629 | 1.58313 / 59.46 | element 7, asphere |
| 13 | -8.57512 | 4.31 | air | asphere |
| 14 | -85.58746 | 1.2 | 1.94595 / 17.98 | element 8 |
| 15 | 387.15199 | 0.15 | air |  |
| 16 | 33.18599 | 3.996 | 1.90366 / 31.31 | element 9 |
| 17 | -268.38356 | 7 | air |  |
| 18 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.764 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 3.3925177E-04 | -5.2745779E-04 | 4.2024877E-04 | -1.1562041E-04 | -1.8158078E-05 | 1.7202824E-05 | -1.5188795E-06 |
| 11 | -1 | 6.8690976E-04 | -6.1122147E-04 | 3.0350201E-04 | 1.1843907E-05 | -4.7964248E-05 | 1.0098062E-05 | 2.463066E-06 |
| 12 | -1 | 2.786694E-04 | 1.0912509E-03 | 3.7191439E-04 | -2.0989596E-04 | 4.2487703E-05 | 7.8240299E-06 | -4.9533244E-06 |
| 13 | -1 | -7.1440831E-04 | 2.0308121E-03 | -5.3394525E-04 | 1.4489887E-04 | -2.3538628E-06 | -9.5952429E-06 | 2.1668545E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | -9.3667453E-07 | 1.693729E-07 | 2.5704502E-08 | -6.7721864E-09 | -3.6247267E-10 | 1.3914117E-10 | 2.2869089E-12 |
| 11 | -1.0479442E-06 | -1.217922E-08 | 4.4113205E-08 | -2.7436668E-09 | -9.2897221E-10 | 9.3549536E-11 | 9.6320963E-12 |
| 12 | 3.1945555E-07 | 1.6976848E-07 | -2.5753811E-08 | -2.1593965E-09 | 6.1083638E-10 | -1.703908E-12 | -6.3644456E-12 |
| 13 | 1.049135E-08 | -7.6013685E-08 | 8.9115015E-09 | 8.4352945E-10 | -2.2027934E-10 | 2.0242399E-12 | 2.1109568E-12 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 10 | -1.4706622E-12 | -3.7130868E-15 | 6.3342203E-15 |
| 11 | -1.2129025E-12 | -3.9796652E-14 | 5.7328465E-15 |
| 12 | 2.5701046E-13 | 2.482575E-14 | -1.5223791E-15 |
| 13 | -9.7110157E-14 | -7.3349333E-15 | 4.8113949E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.71 | mm | 0.0908 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.61 | mm | 0.0424 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
