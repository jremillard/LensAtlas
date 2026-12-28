# Miniature camera lens, 6 elements, 4.58 mm, f/2.05

- lens: US11156803B2/embodiment-4
- source: US11156803B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.58
- f_number: 2.05
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.58 mm at f/2.05, with a half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.426 | air | stop |
| 2 | 1.71 | 0.58 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.546 | 0.134 | air | asphere |
| 4 | 7.335 | 0.24 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.2 | 0.277 | air | asphere |
| 6 | infinity | 0.095 | air |  |
| 7 | 27.338 | 0.493 | 1.584 / 28.2 | element 3, asphere |
| 8 | 10.588 | 0.126 | air | asphere |
| 9 | 2.372 | 0.305 | 1.614 / 26 | element 4, asphere |
| 10 | 2.79 | 0.479 | air | asphere |
| 11 | 5.173 | 0.438 | 1.544 / 56 | element 5, asphere |
| 12 | -6.992 | 0.964 | air | asphere |
| 13 | -2.395 | 0.392 | 1.534 / 55.9 | element 6, asphere |
| 14 | 5.962 | 0.2 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1002 | 5.2181E-02 | -6.9814E-03 | 2.3661E-02 | -3.6925E-02 | 2.9084E-02 | -8.8455E-03 | 0 |
| 3 | 29.481 | -5.2809E-02 | 4.2845E-02 | -1.8975E-02 | -3.6842E-03 | 9.298E-03 | -5.019E-03 | 0 |
| 4 | -9.4135 | -6.9297E-02 | 1.2099E-01 | -4.8387E-02 | -2.394E-02 | 3.4541E-02 | -1.2063E-02 | 0 |
| 5 | 3.3441 | -3.9693E-02 | 9.6638E-02 | 2.827E-03 | -9.675E-02 | 1.0141E-01 | -3.2992E-02 | 0 |
| 7 | 46.537 | -4.5272E-02 | 4.4151E-02 | -1.1246E-01 | 1.4827E-01 | -1.067E-01 | 2.903E-02 | 0 |
| 8 | 0 | -2.4451E-01 | 3.629E-01 | -4.3868E-01 | 2.6143E-01 | -5.8844E-02 | -1.5203E-02 | 7.163E-03 |
| 9 | 1.5808 | -4.0316E-01 | 5.1314E-01 | -5.8167E-01 | 4.5812E-01 | -2.6789E-01 | 1.0281E-01 | -2.3635E-02 |
| 10 | -6.7991 | -2.0996E-01 | 2.2954E-01 | -1.7488E-01 | 9.9701E-02 | -4.6564E-02 | 1.5938E-02 | -3.1673E-03 |
| 11 | -1.0611 | -2.4835E-02 | -7.2103E-02 | 1.245E-01 | -1.1286E-01 | 6.3336E-02 | -2.3047E-02 | 5.1865E-03 |
| 12 | -23.618 | 2.8139E-02 | -5.8743E-02 | 6.2806E-02 | -3.29E-02 | 8.6958E-03 | -1.0275E-03 | -4.6689E-06 |
| 13 | -0.87568 | -7.9803E-02 | 2.9932E-02 | 3.9126E-03 | -4.0738E-03 | 1.0592E-03 | -1.4872E-04 | 1.2263E-05 |
| 14 | -90 | -5.8665E-02 | 2.0737E-02 | -5.7018E-03 | 1.3404E-03 | -2.7307E-04 | 4.01E-05 | -3.6742E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 2.5074E-03 | 0 |
| 10 | 2.6116E-04 | 0 |
| 11 | -6.417E-04 | 3.2953E-05 |
| 12 | 1.2609E-05 | -8.5189E-07 |
| 13 | -5.6107E-07 | 1.103E-08 |
| 14 | 1.8644E-07 | -4.0114E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.68 | mm | 0.0694 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.9 | mm | 0.239 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.2 | mm | 0.162 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
