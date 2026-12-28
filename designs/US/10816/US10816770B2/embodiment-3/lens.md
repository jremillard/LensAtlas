# Miniature camera lens, 6 elements, 3.706 mm, f/2.05

- lens: US10816770B2/embodiment-3
- source: US10816770B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.706
- f_number: 2.05
- half_field_deg: 38.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.706 mm at f/2.05, with a half field
of 38.28 degrees.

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
- Half field: 38.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.877 | 0.215 | 1.9591 / 17.47 | 1 in the patent, element 1, asphere |
| 3 | 1.335 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.339 | 0.533 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 11.313 | 0.188 | air | 4 in the patent, asphere |
| 6 | 2.264 | 0.231 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.81 | 0.476 | air | 6 in the patent, asphere |
| 8 | -4.388 | 0.362 | 1.7725 / 49.6 | 7 in the patent, element 4, asphere |
| 9 | -2.469 | 0.425 | air | 8 in the patent, asphere |
| 10 | -0.998 | 0.23 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.273 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.877 | 0.835 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.247 | 0.825 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44603 | -1.179E-01 | 3.4429E-02 | -1.9417E-02 | -1.1342E-02 | -1.3908E-02 | 6.875E-02 | -4.1233E-02 |
| 3 | -2.8003 | -1.5146E-01 | 1.6385E-01 | -6.5253E-02 | -2.0343E-01 | 1.447E-01 | 2.8039E-01 | -2.5015E-01 |
| 4 | 0.53474 | -2.747E-01 | 2.5965E-01 | -2.1072E-01 | -1.5931E-01 | 1.4837E-01 | 2.0643E-01 | -2.0705E-01 |
| 5 | 0 | -1.4425E-01 | 1.1968E-01 | -8.4868E-02 | -3.1832E-02 | 4.2077E-02 | -2.7368E-02 | 4.5553E-02 |
| 6 | -4.4017 | -2.002E-01 | -1.9665E-02 | -1.7867E-02 | 9.1923E-02 | -2.4371E-02 | -1.9552E-01 | 2.1059E-01 |
| 7 | -9.7284 | -1.2142E-01 | -1.1157E-01 | 2.5945E-02 | 1.1996E-01 | -1.115E-01 | -1.0637E-01 | 1.4253E-01 |
| 8 | 0 | -1.5531E-01 | -3.3146E-02 | -6.908E-02 | -8.7667E-03 | 6.1388E-03 | 3.6697E-02 | 2.7847E-02 |
| 9 | 2.84 | -1.2089E-01 | 2.1251E-02 | -1.0144E-03 | -1.343E-02 | 8.3354E-03 | 1.2104E-02 | 5.3674E-03 |
| 10 | -6.0795 | -5.2907E-02 | 1.5948E-02 | -8.0561E-03 | 5.545E-03 | -2.4265E-03 | -4.41E-03 | 1.3899E-03 |
| 11 | -5.6495 | 3.2504E-02 | -1.3971E-02 | 2.3072E-03 | -2.6981E-04 | -1.2467E-04 | 1.8152E-04 | -6.9623E-05 |
| 12 | -17.127 | -1.3623E-01 | 2.9808E-02 | 7.8944E-04 | -2.1038E-05 | -1.4031E-04 | -4.1298E-05 | 9.1159E-06 |
| 13 | -5.9952 | -5.8293E-02 | 1.4138E-02 | -2.5704E-03 | 1.9312E-04 | 2.7692E-07 | -8.5391E-07 | 1.5052E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.706 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.28 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
