# Miniature camera lens, 6 elements, 3.14 mm, f/2.03

- lens: US11156803B2/embodiment-7
- source: US11156803B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.14
- f_number: 2.03
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.14 mm at f/2.03, with a half field of 41.8 degrees.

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
| 1 | infinity | -0.281 | air | stop |
| 2 | 1.189 | 0.45 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.915 | 0.074 | air | asphere |
| 4 | 10.263 | 0.22 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.263 | 0.161 | air | asphere |
| 6 | infinity | 0.044 | air |  |
| 7 | 4.302 | 0.285 | 1.544 / 56 | element 3, asphere |
| 8 | 8.372 | 0.25 | air | asphere |
| 9 | 24.414 | 0.269 | 1.566 / 37.4 | element 4, asphere |
| 10 | 3.92 | 0.21 | air | asphere |
| 11 | 1.289 | 0.394 | 1.544 / 56 | element 5, asphere |
| 12 | 5.168 | 0.546 | air | asphere |
| 13 | -1.849 | 0.35 | 1.534 / 55.9 | element 6, asphere |
| 14 | 4.495 | 0.15 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.44043 | -4.0894E-02 | 1.088E-02 | 2.4502E-02 | -6.8113E-01 | 1.4747E+00 | -1.278E+00 | 0 |
| 3 | -7.116 | -2.1386E-01 | 3.7596E-01 | -4.6432E-01 | 4.5396E-01 | -4.4787E-01 | 0 | 0 |
| 4 | -22.204 | -3.2019E-01 | 9.3834E-01 | -1.1221E+00 | 8.3009E-01 | -2.6091E-01 | 0 | 0 |
| 5 | -31.559 | -6.2355E-02 | 6.2646E-01 | -1.1864E-01 | -1.6142E+00 | 3.3612E+00 | -1.445E+00 | 0 |
| 7 | 16.229 | -2.9098E-01 | 5.451E-02 | -4.5059E-01 | 1.6396E+00 | -4.4017E+00 | 4.2309E+00 | 0 |
| 8 | 60.377 | -1.7145E-01 | -6.4545E-01 | 4.5324E+00 | -1.9807E+01 | 4.8869E+01 | -6.949E+01 | 5.2484E+01 |
| 9 | -50 | -4.6927E-01 | 1.1972E+00 | -2.9639E+00 | 4.94E+00 | -5.2429E+00 | 3.1308E+00 | -7.8542E-01 |
| 10 | -4.857 | -9.1126E-01 | 1.9538E+00 | -3.4635E+00 | 4.3782E+00 | -3.3738E+00 | 1.4946E+00 | -3.5018E-01 |
| 11 | -5.9641 | -2.315E-01 | 1.6657E-01 | -1.1783E-01 | 3.4486E-02 | -2.6557E-02 | 3.5363E-02 | -1.8359E-02 |
| 12 | 0 | -2.14E-02 | -2.6248E-01 | 5.5862E-01 | -5.9102E-01 | 3.6793E-01 | -1.4056E-01 | 3.2243E-02 |
| 13 | -1.1446 | -3.4817E-01 | 3.0344E-01 | 5.0653E-02 | -1.6486E-01 | 9.1366E-02 | -2.5559E-02 | 4.0124E-03 |
| 14 | -65.908 | -2.2286E-01 | 1.7466E-01 | -6.2655E-02 | 2.0043E-03 | 5.9405E-03 | -2.1337E-03 | 3.5076E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.5858E+01 | 0 |
| 9 | 0 | 0 |
| 10 | 3.3499E-02 | 0 |
| 11 | 4.0706E-03 | -3.3245E-04 |
| 12 | -4.0562E-03 | 2.1425E-04 |
| 13 | -3.3734E-04 | 1.1852E-05 |
| 14 | -2.9167E-05 | 9.911E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.24 | mm | 0.0579 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.87 | mm | 0.127 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
