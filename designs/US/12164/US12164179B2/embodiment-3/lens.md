# Miniature camera lens, 7 elements, 6.691 mm, f/1.85

- lens: US12164179B2/embodiment-3
- source: US12164179B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.691
- f_number: 1.85
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.691 mm at f/1.85, with a half field
of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.706 | air | stop in the patent, stop |
| 2 | 2.576 | 0.991 | 1.5346 / 55.69 | 1 in the patent, element 1, asphere |
| 3 | 13.862 | 0.1 | air | 2 in the patent, asphere |
| 4 | 12.597 | 0.31 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.024 | 0.515 | air | 4 in the patent, asphere |
| 6 | -14.847 | 0.596 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -17.473 | 0.03 | air | 6 in the patent, asphere |
| 8 | 49.658 | 0.4 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -71.197 | 0.739 | air | 8 in the patent, asphere |
| 10 | -18.049 | 0.422 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | -23.833 | 0.311 | air | 10 in the patent, asphere |
| 12 | 3.5 | 0.769 | 1.5438 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 6.708 | 0.973 | air | 12 in the patent, asphere |
| 14 | -6.256 | 0.62 | 1.5438 / 56.03 | 13 in the patent, element 7, asphere |
| 15 | 6.256 | 0.335 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 | 15 in the patent |
| 17 | infinity | 0.479 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16281 | -9.3038E-04 | 9.9594E-04 | -1.2805E-03 | 7.6333E-04 | -1.5116E-04 | -8.6463E-05 | 5.8214E-05 |
| 3 | 0 | -8.4614E-03 | 2.1311E-03 | 1.9639E-03 | -8.0226E-04 | -1.3975E-03 | 1.4462E-03 | -5.8877E-04 |
| 4 | 0 | -1.2264E-02 | 7.2687E-03 | 2.1956E-03 | -4.2776E-03 | 2.693E-03 | -1.0498E-03 | 3.1537E-04 |
| 5 | 0 | 8.9061E-03 | -4.9648E-02 | 1.4563E-01 | -2.3104E-01 | 2.2947E-01 | -1.4459E-01 | 5.614E-02 |
| 6 | 0 | -3.5914E-03 | -5.6947E-02 | 1.6757E-01 | -2.8727E-01 | 2.9806E-01 | -1.9169E-01 | 7.4643E-02 |
| 7 | 0 | -1.6444E-01 | 3.06E-01 | -4.4152E-01 | 4.46E-01 | -3.0596E-01 | 1.3776E-01 | -3.8989E-02 |
| 8 | 0 | -1.4799E-01 | 2.4501E-01 | -3.5023E-01 | 3.5371E-01 | -2.4256E-01 | 1.091E-01 | -3.0891E-02 |
| 9 | 0 | -2.77E-02 | 1.3599E-02 | -2.2908E-02 | 2.4276E-02 | -1.598E-02 | 6.4868E-03 | -1.5939E-03 |
| 10 | 0 | 8.1379E-03 | -1.0498E-02 | 5.0116E-03 | -2.8195E-03 | 1.2956E-03 | -4.2474E-04 | 8.7727E-05 |
| 11 | 0 | -1.6698E-02 | -2.8423E-03 | 3.9526E-03 | -1.8096E-03 | 4.9207E-04 | -8.0937E-05 | 7.8203E-06 |
| 12 | -0.67859 | -2.4958E-02 | -6.0206E-03 | 2.3808E-03 | -4.7525E-04 | 6.3198E-05 | -5.3407E-06 | 2.7092E-07 |
| 13 | 0 | 1.3916E-02 | -1.6196E-02 | 4.6868E-03 | -8.4349E-04 | 1.0009E-04 | -7.7027E-06 | 3.6719E-07 |
| 14 | 0 | -1.8593E-02 | -1.9452E-03 | 1.3387E-03 | -2.0886E-04 | 1.743E-05 | -8.8073E-07 | 2.7093E-08 |
| 15 | 0 | -2.582E-02 | 1.488E-03 | 7.448E-05 | -1.7695E-05 | 1.3719E-06 | -7.1143E-08 | 2.677E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.3674E-05 | 1.1333E-06 |
| 3 | 1.158E-04 | -9.13E-06 |
| 4 | -6.3014E-05 | 5.7713E-06 |
| 5 | -1.2236E-02 | 1.1468E-03 |
| 6 | -1.6121E-02 | 1.4835E-03 |
| 7 | 6.3079E-03 | -4.461E-04 |
| 8 | 5.0106E-03 | -3.5521E-04 |
| 9 | 2.1853E-04 | -1.2729E-05 |
| 10 | -1.022E-05 | 5.1027E-07 |
| 11 | -4.0747E-07 | 8.7946E-09 |
| 12 | -7.5121E-09 | 8.7592E-11 |
| 13 | -9.7898E-09 | 1.1107E-10 |
| 14 | -4.6909E-10 | 3.5154E-12 |
| 15 | -6.1032E-11 | 5.91E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.691 | mm | 0.0268 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.725 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.403 | mm | 0.139 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -200 | mm | 1.6 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.321 | mm | 0.347 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -134.296 | mm | 1.07 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.37 | mm | 0.099 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.635 | mm | 0.0451 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 6.247 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -17.5635), `f_element4` (calculated 43.7208):
  computed at 546/550 nm (the patent calls 550 nm its d line), not with the listed d-line indices.
- **Doubtful value** `ih` (calculated 7.41622): not a file error; 'nan' is a ray-trace failure. The
  surface 14/15 polynomials diverge at the very edge: a robust trace gives 5.83 at 40 deg and 7.42
  at 42.5 deg against IH 6.247.
