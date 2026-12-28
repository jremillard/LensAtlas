# Miniature camera lens, 5 elements, 2.53 mm, f/2.43

- lens: US9557535B1/embodiment-9
- source: US9557535B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.43
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.53 mm at f/2.43, with a half field of 42.7 degrees.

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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.083 | air | stop |
| 2 | 1.442 | 0.208 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.426 | 0.038 | air | asphere |
| 4 | 4.075 | 0.304 | 1.53 / 55.8 | element 2, asphere |
| 5 | 31.927 | 0.249 | air | asphere |
| 6 | 65.81 | 0.2 | 1.633 / 23.4 | element 3, asphere |
| 7 | 2.96 | 0.145 | air | asphere |
| 8 | -12.447 | 0.89 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.797 | 0.13 | air | asphere |
| 10 | 1.744 | 0.35 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.572 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21972 | -7.6792E-02 | 8.3407E-01 | -9.3609E+00 | 4.9812E+01 | -1.5289E+02 | 2.3741E+02 | -1.47E+02 |
| 3 | 1.892 | 1.1168E-01 | -4.8708E-01 | 7.7743E+00 | -5.1373E+01 | 1.6027E+02 | -2.4968E+02 | 1.4664E+02 |
| 4 | -90 | 2.2638E-01 | 7.4909E-01 | -8.2133E+00 | 5.2191E+01 | -1.8458E+02 | 3.3182E+02 | -2.3682E+02 |
| 5 | 90 | -1.6769E-01 | -1.1721E+00 | 1.2419E+01 | -6.897E+01 | 2.0525E+02 | -3.1363E+02 | 1.9313E+02 |
| 6 | 90 | -8.1843E-01 | 1.3703E+00 | -1.2269E+01 | 6.8366E+01 | -2.0383E+02 | 3.1426E+02 | -1.9577E+02 |
| 7 | -88.871 | -2.3253E-01 | 3.1816E-01 | -2.7918E+00 | 1.3183E+01 | -2.7369E+01 | 2.7413E+01 | -1.0718E+01 |
| 8 | -90 | 1.5963E-02 | 2.0249E-01 | -8.1794E-01 | 1.947E+00 | -2.5618E+00 | 1.7227E+00 | -4.7921E-01 |
| 9 | -4.0203 | -3.653E-01 | 6.4499E-01 | -8.9336E-01 | 8.3566E-01 | -3.5492E-01 | 4.1716E-02 | 4.6314E-03 |
| 10 | -34.02 | -3.2683E-01 | 1.5594E-01 | -8.3492E-02 | 6.0841E-02 | -2.2181E-02 | 3.3277E-03 | -1.4578E-04 |
| 11 | -4.1078 | -1.9528E-01 | 1.188E-01 | -5.5476E-02 | 1.5524E-02 | -2.3204E-03 | 1.1856E-04 | 5.3449E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
