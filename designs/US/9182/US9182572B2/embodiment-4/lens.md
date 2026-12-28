# Miniature camera lens, 5 elements, 2.93 mm, f/2.46

- lens: US9182572B2/embodiment-4
- source: US9182572B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.46
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.93 mm at f/2.46, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.118 | air | stop |
| 2 | 1.307 | 0.368 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.641 | 0.278 | air | asphere |
| 4 | -1.393 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -4.054 | 0.035 | air | asphere |
| 6 | 1.625 | 0.32 | 1.544 / 55.9 | element 3, asphere |
| 7 | -97.212 | 0.455 | air | asphere |
| 8 | -0.606 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.887 | 0.03 | air | asphere |
| 10 | 1.015 | 0.727 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.096 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0548 | -1.2048E-04 | 3.4305E-01 | -2.7379E+00 | 7.195E+00 | -1.0464E+01 | 2.2802E+00 | 0 |
| 3 | -45.398 | -6.1521E-02 | -1.5413E+00 | 8.2684E+00 | -3.4355E+01 | 6.5511E+01 | -4.6917E+01 | 0 |
| 4 | -2.0188 | -7.4568E-02 | -1.3923E+00 | 6.8141E+00 | -2.2845E+01 | 5.3134E+01 | -5.1153E+01 | 1.0965E+01 |
| 5 | 12.123 | -3.3466E-01 | -3.9747E-01 | 5.7799E+00 | -1.7272E+01 | 3.0515E+01 | -2.5151E+01 | 6.7674E+00 |
| 6 | -9.8882 | -1.0455E-01 | -9.6212E-02 | 6.2728E-01 | -1.3278E+00 | 1.0454E+00 | -2.0091E-01 | -9.1191E-02 |
| 7 | -1 | 3.3303E-01 | -9.1616E-01 | 1.3031E+00 | -1.1128E+00 | 4.0716E-01 | 4.4303E-02 | -4.7764E-02 |
| 8 | -4.4849 | 6.9037E-02 | -6.7405E-01 | 1.6329E+00 | -1.6524E+00 | 8.6025E-01 | -2.2823E-01 | 2.4392E-02 |
| 9 | -4.1675 | 4.232E-02 | -4.2671E-01 | 9.4981E-01 | -8.1286E-01 | 3.4346E-01 | -7.2336E-02 | 6.0758E-03 |
| 10 | -7.1309 | -1.4197E-01 | 7.5822E-02 | -3.2034E-02 | 1.0793E-02 | -2.2843E-03 | 2.5755E-04 | -1.1788E-05 |
| 11 | -5.98 | -5.05E-02 | 1.8944E-03 | 5.2119E-03 | -2.7022E-03 | 6.0632E-04 | -6.4652E-05 | 2.6871E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.43 | mm | 0.0274 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.23 | mm | 0.0498 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
