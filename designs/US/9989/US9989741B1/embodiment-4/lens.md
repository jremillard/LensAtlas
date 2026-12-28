# Camera lens, 5 elements, 10.69 mm, f/2.81

- lens: US9989741B1/embodiment-4
- source: US9989741B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.69
- f_number: 2.81
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.69 mm at f/2.81, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.442 | air | stop |
| 2 | 3.861 | 1.921 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.41 | 0.19 | air | asphere |
| 4 | -3.797 | 1.948 | 1.639 / 23.3 | element 2, asphere |
| 5 | -9.347 | 0.05 | air | asphere |
| 6 | 25.256 | 0.4 | 1.544 / 56 | element 3, asphere |
| 7 | 21.101 | 0.05 | air | asphere |
| 8 | 4.213 | 0.951 | 1.614 / 26 | element 4, asphere |
| 9 | 3.422 | 0.31 | air | asphere |
| 10 | infinity | 0.414 | air |  |
| 11 | 19.868 | 0.443 | 1.544 / 56 | element 5, asphere |
| 12 | 6.511 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 3.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.090541 | -2.2947E-03 | 3.4578E-04 | -6.2269E-04 | 2.9838E-04 | -8.7934E-05 | 1.2744E-05 | -7.0842E-07 |
| 3 | -7.795 | 1.2366E-02 | 9.7374E-04 | -8.2587E-03 | 6.4731E-03 | -2.7933E-03 | 6.3487E-04 | -5.7767E-05 |
| 4 | -0.48954 | 3.4012E-02 | -6.0992E-03 | -5.536E-03 | 5.9158E-03 | -2.7966E-03 | 6.6752E-04 | -6.3134E-05 |
| 5 | 13.048 | 2.3595E-02 | -2.8048E-02 | 3.8778E-02 | -2.9353E-02 | 1.1008E-02 | -1.9983E-03 | 1.4582E-04 |
| 6 | 67.947 | -6.3118E-03 | -2.9458E-02 | 7.4703E-02 | -5.8183E-02 | 1.9568E-02 | -2.8292E-03 | 1.4309E-04 |
| 7 | 4.0739 | -1.0778E-02 | -6.0516E-02 | 1.4987E-01 | -1.4483E-01 | 6.8034E-02 | -1.5811E-02 | 1.4937E-03 |
| 8 | -3.6243 | 7.0161E-03 | -5.3572E-02 | 1.0203E-01 | -1.004E-01 | 4.7803E-02 | -1.0612E-02 | 8.6915E-04 |
| 9 | -2.2158 | -1.3452E-02 | 1.0699E-02 | -1.5614E-02 | 1.9093E-02 | -1.7161E-02 | 8.039E-03 | -1.3544E-03 |
| 11 | -90 | -1.1386E-01 | 2.0377E-02 | -5.347E-03 | 1.0265E-02 | -1.4202E-02 | 7.0938E-03 | -1.152E-03 |
| 12 | -47.573 | -7.5427E-02 | 1.247E-02 | 6.4661E-03 | -8.21E-03 | 3.4407E-03 | -6.2312E-04 | 3.5957E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.69 | mm | 0.0428 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.6 | mm | 0.0928 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -243.99 | mm | 1.95 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -54.68 | mm | 0.437 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.01 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
