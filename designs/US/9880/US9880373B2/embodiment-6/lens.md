# Miniature camera lens, 5 elements, 6.01 mm, f/2.8

- lens: US9880373B2/embodiment-6
- source: US9880373B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: 2.8
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.01 mm at f/2.8, with a half field of 25.7 degrees.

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
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.436 | air | stop |
| 2 | 1.531 | 1.068 | 1.53 / 55.8 | element 1, asphere |
| 3 | 54.067 | 0.221 | air | asphere |
| 4 | -3.887 | 0.3 | 1.65 / 21.5 | element 2, asphere |
| 5 | -39.267 | 0.148 | air | asphere |
| 6 | -4.233 | 0.32 | 1.65 / 21.5 | element 3, asphere |
| 7 | -4.861 | 0.769 | air | asphere |
| 8 | -18.62 | 0.823 | 1.544 / 56 | element 4, asphere |
| 9 | 4.009 | 0.323 | air | asphere |
| 10 | -100 | 1.198 | 1.639 / 23.5 | element 5, asphere |
| 11 | -52.301 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4285 | 5.0162E-02 | 8.5032E-03 | -4.6244E-04 | 3.8855E-03 | -1.355E-03 | 0 | 0 |
| 3 | -9.4628 | 3.7702E-02 | -2.8467E-02 | -2.6098E-02 | 1.1042E-02 | 4.5001E-03 | 0 | 0 |
| 4 | -23.684 | 5.7703E-02 | -2.8271E-01 | 4.5691E-01 | -6.9522E-01 | 6.7615E-01 | -2.6225E-01 | 0 |
| 5 | -90 | 4.5484E-02 | -4.3623E-01 | 2.0866E-01 | 3.8424E-01 | -5.2115E-01 | 1.8081E-01 | 0 |
| 6 | -0.000000000000000032549 | -5.077E-02 | 7.3058E-02 | -1.2662E+00 | 3.4427E+00 | -3.7655E+00 | 1.4062E+00 | 3.6434E-02 |
| 7 | -2.295 | 4.7219E-02 | 1.2163E-01 | -3.7933E-01 | 1.1938E+00 | -1.4998E+00 | 7.5271E-01 | -1.0623E-01 |
| 8 | -2.5657 | -3.9372E-02 | -3.8446E-02 | 6.1743E-02 | -3.1998E-02 | 6.3736E-03 | 6.6901E-05 | -1.1614E-04 |
| 9 | -25.399 | 1.392E-02 | -4.5974E-02 | 2.8379E-02 | -9.5644E-03 | 1.8122E-03 | -1.8641E-04 | 8.0409E-06 |
| 10 | -1.3963 | -8.3179E-03 | -4.674E-03 | -1.6234E-03 | 2.2962E-03 | -8.1429E-04 | 1.3018E-04 | -7.9548E-06 |
| 11 | 0.000000022647 | -1.7977E-02 | -6.0815E-03 | 3.8442E-03 | -9.6053E-04 | 1.1465E-04 | -5.3314E-06 | 3.0672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.65 | mm | 0.0532 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -63.02 | mm | 0.504 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 170.03 | mm | 1.36 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
