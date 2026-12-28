# Miniature camera lens, 6 elements, 3.985 mm, f/2.2

- lens: US10914922B2/embodiment-3
- source: US10914922B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.985
- f_number: 2.2
- half_field_deg: 44.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.985 mm at f/2.2, with a half field of
44.39 degrees.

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
- Half field: 44.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.313 | 0.351 | 1.603 / 65.44 | 1 in the patent, element 1, asphere |
| 3 | 5.982 | 0.067 | air | 2 in the patent, asphere |
| 4 | 2.621 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.331 | 0.397 | air | 4 in the patent, asphere |
| 6 | -13.901 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 9.762 | 0.05 | air | 6 in the patent, asphere |
| 8 | 6.564 | 0.627 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -6.067 | 0.691 | air | 8 in the patent, asphere |
| 10 | -48.341 | 0.472 | 1.7725 / 49.46 | 9 in the patent, element 5, asphere |
| 11 | -2.686 | 0.938 | air | 10 in the patent, asphere |
| 12 | -1.74 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.747 | 0.141 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.97452 | 2.3318E-02 | -1.429E-03 | 1.6374E-02 | 2.7015E-03 | -1.3621E-02 | 1.2994E-02 | 0 |
| 3 | -116.65 | 3.0116E-02 | -1.9361E-02 | 3.072E-02 | 2.7946E-02 | -2.1095E-02 | -4.4242E-02 | 4.2303E-02 |
| 4 | 0.38425 | -9.2872E-02 | 3.7945E-02 | 1.4076E-02 | -1.7542E-02 | -9.5516E-03 | 3.9013E-03 | 2.7841E-04 |
| 5 | 0 | -6.3848E-02 | -6.2525E-03 | 9.7485E-03 | -4.4156E-03 | -1.4476E-02 | 1.2275E-03 | -1.7368E-03 |
| 6 | 0 | -7.3843E-02 | -2.7335E-02 | 4.3728E-03 | -1.1248E-02 | -1.0853E-02 | -8.7134E-04 | 7.5651E-03 |
| 7 | 51.843 | -9.3044E-02 | 2.5027E-02 | 2.9944E-03 | -1.237E-02 | 7.451E-03 | -7.5411E-04 | 0 |
| 8 | -11.361 | -7.7101E-02 | 3.6063E-02 | -4.1258E-03 | -4.9699E-04 | 7.9881E-04 | -2.5203E-04 | 8.8127E-05 |
| 9 | -40.561 | -7.2113E-02 | -3.3051E-03 | -3.3928E-03 | 4.1395E-03 | -1.4185E-03 | 8.4624E-05 | 3.0573E-04 |
| 10 | -182.83 | -5.3201E-03 | 2.5876E-03 | -2.8788E-03 | 2.751E-04 | 2.3069E-05 | 1.0596E-05 | -3.5456E-06 |
| 11 | -0.49095 | 2.497E-02 | 6.0012E-03 | -2.1193E-03 | 2.2903E-04 | -6.2921E-06 | -6.4649E-07 | 2.5101E-08 |
| 12 | -3.3116 | -3.1253E-02 | 6.7948E-03 | 1.0768E-04 | -7.0249E-05 | -5.5343E-06 | 1.4194E-06 | -6.0423E-08 |
| 13 | 3.3847 | -2.8982E-02 | 3.3272E-03 | -2.5363E-04 | 6.3412E-06 | -4.4569E-06 | 7.695E-07 | -3.9748E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.985 | mm | 0.0159 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
