# Wide-angle lens, 4 elements, 3.26 mm, f/2.35

- lens: US9784945B1/embodiment-3
- source: US9784945B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.35
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.26 mm at f/2.35, with a half field of 67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.455 | 1.237 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.923 | 2.131 | air | asphere |
| 3 | infinity | 0.134 | air | stop |
| 4 | 3.793 | 1.916 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.701 | 0.12 | air | asphere |
| 6 | -5.761 | 0.889 | 1.535 / 55.7 | element 3, asphere |
| 7 | -7.464 | 0.28 | air | asphere |
| 8 | 17.522 | 0.664 | 1.64 / 23.3 | element 4, asphere |
| 9 | 3.33 | 0.45 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 1.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.6023E-02 | -7.0173E-03 | 1.3866E-03 | -2.0181E-04 | 1.6431E-05 | -5.4507E-07 |
| 2 | -50.567 | 1.507E-01 | -9.6247E-02 | 5.8049E-02 | -2.2531E-02 | 4.7548E-03 | -3.9879E-04 |
| 4 | -75.837 | 1.4426E-01 | -2.5819E-01 | 3.2743E-01 | -2.6735E-01 | 1.1803E-01 | -2.0658E-02 |
| 5 | -2.4032 | 8.283E-02 | -4.3684E-02 | -3.2178E-02 | 3.9521E-02 | -1.5453E-02 | 2.1382E-03 |
| 6 | -25.794 | 9.7693E-02 | -5.576E-02 | -5.4057E-03 | 1.558E-02 | -6.5808E-03 | 9.4097E-04 |
| 7 | 11.939 | -2.2203E-01 | 1.6094E-01 | -7.6366E-02 | 2.6249E-02 | -6.2691E-03 | 7.456E-04 |
| 8 | -36.06 | -3.1869E-01 | 8.1974E-02 | 5.1282E-02 | -4.0969E-02 | 1.0601E-02 | -9.5102E-04 |
| 9 | -0.76093 | -1.3933E-01 | 5.5184E-02 | -1.311E-02 | 1.6995E-03 | -1.0927E-04 | 3.3346E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.69 | mm | 0.462 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
