# Miniature camera lens, 6 elements, 3.33 mm, f/2.2

- lens: US9557530B2/embodiment-2
- source: US9557530B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.2
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.33 mm at f/2.2, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.792 | 0.342 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.961 | 0.097 | air | asphere |
| 4 | 1.324 | 0.245 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.73 | 0.071 | air | asphere |
| 6 | 1.926 | 0.214 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.05 | 0.256 | air | asphere |
| 8 | 42.585 | 0.669 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.162 | 0.082 | air | asphere |
| 10 | -0.737 | 0.484 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.517 | 0.035 | air | asphere |
| 12 | 1.465 | 0.858 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.259 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.743 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.054007 | -2.7553E-02 | 5.7689E-02 | -2.0343E-01 | 3.3423E-01 | -2.6114E-01 | -1.604E-02 | 0 |
| 3 | -8.4396 | -1.0648E-01 | -6.0032E-02 | -5.2902E-02 | 2.105E-01 | -3.6068E-01 | 5.099E-02 | 0 |
| 4 | -3.5772 | -2.9635E-02 | -1.1689E-01 | -4.0556E-01 | 2.1513E-01 | 3.2527E-01 | -5.4953E-01 | 0 |
| 5 | 1.4637 | -1.8898E-01 | 9.3961E-02 | -8.5834E-01 | 3.4633E-01 | 9.1488E-01 | -6.7797E-01 | 0 |
| 6 | 1.8924 | -4.0692E-01 | 2.4836E-01 | -7.8639E-01 | 1.214E+00 | -5.7359E-01 | 2.99E-02 | 0 |
| 7 | -9.3246 | -7.8705E-02 | -1.0176E-02 | -3.8702E-01 | 1.4648E+00 | -1.6404E+00 | 5.9649E-01 | 0 |
| 8 | -1.3112 | -3.9818E-02 | -9.1419E-02 | 3.3575E-01 | -1.0175E+00 | 1.4977E+00 | -8.8453E-01 | 1.4685E-01 |
| 9 | -5.1739 | -1.509E-01 | 8.5298E-03 | -4.6691E-02 | 1.1933E-01 | -5.274E-02 | 2.9173E-03 | 0 |
| 10 | -4.8631 | -2.2948E-01 | 6.4197E-01 | -1.4747E+00 | 2.1851E+00 | -1.7554E+00 | 7.0899E-01 | -1.2049E-01 |
| 11 | -16.457 | -3.9191E-01 | 7.9766E-01 | -1.0267E+00 | 8.5499E-01 | -4.0601E-01 | 9.9161E-02 | -9.6925E-03 |
| 12 | -0.5626 | -5.4367E-01 | 5.1063E-01 | -4.5969E-01 | 2.7912E-01 | -9.7579E-02 | 1.7926E-02 | -1.3572E-03 |
| 13 | -1.7704 | -2.2783E-01 | 1.4246E-01 | -6.7803E-02 | 2.137E-02 | -4.1906E-03 | 4.6013E-04 | -2.1482E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.29 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.25 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.92 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 37.07 | mm | 0.297 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
