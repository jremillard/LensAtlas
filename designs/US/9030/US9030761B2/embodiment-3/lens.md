# Miniature camera lens, 3 elements, 3.07 mm, f/3.2

- lens: US9030761B2/embodiment-3
- source: US9030761B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 3.2
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.07 mm at f/3.2, with a half field of
41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.043 | air | stop |
| 2 | 1.947 | 0.994 | 1.607 / 26.6 | element 1, asphere |
| 3 | 4.571 | 0.246 | air | asphere |
| 4 | -1.785 | 0.575 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.247 | 0.09 | air | asphere |
| 6 | 0.973 | 0.35 | 1.535 / 55.7 | element 3, asphere |
| 7 | 0.792 | 1.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2689 | -9.1085E-02 | 1.3762E+00 | -8.7212E+00 | 2.5701E+01 | -3.5436E+01 | 3.2095E+01 | -2.228E+01 |
| 3 | 0.90875 | 4.7385E-01 | -1.7302E+00 | 4.9195E+00 | -1.1181E+01 | 1.7645E+01 | -1.6183E+01 | 6.3018E+00 |
| 4 | -17.506 | 4.8269E-01 | 1.3122E-01 | -2.8507E+00 | 7.1847E+00 | -9.4427E+00 | 6.5442E+00 | -1.9115E+00 |
| 5 | -0.23104 | 4.4701E-01 | -1.8062E-01 | 1.8746E-02 | 2.5299E-01 | -3.633E-01 | 1.859E-01 | -3.1598E-02 |
| 6 | -1.7532 | -1.278E-01 | 4.8297E-02 | -9.7496E-03 | 9.5767E-04 | 1.4877E-04 | -5.8714E-05 | 4.697E-06 |
| 7 | -3.1769 | -1.9919E-02 | -1.9048E-02 | 1.4407E-02 | -4.8822E-03 | 1.0623E-03 | -1.3584E-04 | 7.1404E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.52 | mm | 0.0442 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.34 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
