# Camera lens, 5 elements, 10.35 mm, f/2.75

- lens: US9989741B1/embodiment-2
- source: US9989741B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.35
- f_number: 2.75
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.35 mm at f/2.75, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop |
| 2 | 4.298 | 1.754 | 1.545 / 56.1 | element 1, asphere |
| 3 | -5.199 | 0.088 | air | asphere |
| 4 | -3.385 | 2.12 | 1.584 / 28.2 | element 2, asphere |
| 5 | -14.089 | 0.05 | air | asphere |
| 6 | infinity | 0.551 | 1.544 / 56 | element 3, asphere |
| 7 | -35.19 | 0.05 | air | asphere |
| 8 | 1.905 | 0.446 | 1.559 / 40.4 | element 4, asphere |
| 9 | 1.697 | 0.499 | air | asphere |
| 10 | infinity | 1.225 | air |  |
| 11 | -8.552 | 0.4 | 1.511 / 56.8 | element 5, asphere |
| 12 | -100 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3632 | -2.0347E-03 | -1.1295E-03 | 4.9797E-04 | -5.0419E-04 | 2.1213E-04 | -4.7416E-05 | 4.1558E-06 |
| 3 | -1.1127 | 1.3759E-02 | -5.2846E-03 | -2.1918E-03 | 5.1555E-04 | 3.8051E-04 | -1.5086E-04 | 1.5729E-05 |
| 4 | -0.66242 | 3.674E-02 | -1.1482E-02 | 1.8215E-03 | -1.1377E-03 | 8.0498E-04 | -2.113E-04 | 1.9798E-05 |
| 5 | 29.817 | 4.5319E-02 | -1.2498E-01 | 1.7139E-01 | -1.2E-01 | 4.4864E-02 | -8.6065E-03 | 6.8383E-04 |
| 6 | 0 | 5.3359E-02 | -1.7223E-01 | 2.3212E-01 | -1.5553E-01 | 5.3832E-02 | -9.0688E-03 | 5.8149E-04 |
| 7 | -90 | -1.8278E-02 | -1.9757E-02 | 5.7179E-02 | -4.7083E-02 | 1.7145E-02 | -2.6649E-03 | 1.1201E-04 |
| 8 | -4.5765 | -8.9523E-03 | -4.9165E-03 | 8.4901E-03 | -4.2832E-03 | -3.0519E-03 | 2.7175E-03 | -5.2312E-04 |
| 9 | -2.5193 | -1.0248E-02 | -1.7229E-03 | -7.8338E-03 | 1.6135E-02 | -1.369E-02 | 5.5617E-03 | -8.4373E-04 |
| 11 | 20.659 | -5.5386E-02 | 1.1601E-02 | -5.0672E-03 | 2.6458E-03 | -1.0857E-03 | 2.6167E-04 | -1.4125E-05 |
| 12 | -90 | -5.3E-02 | 8.8368E-03 | -6.2132E-04 | -1.0653E-03 | 5.6079E-04 | -1.2439E-04 | 1.1501E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.35 | mm | 0.0414 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.23 | mm | 0.0658 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 64.68 | mm | 0.517 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -120.27 | mm | 0.962 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.33 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
