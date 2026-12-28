# Miniature camera lens, 5 elements, 5 mm, f/2.47

- lens: US8498061B2/example-2
- source: US8498061B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 5 mm at f/2.47.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 9.101 | 0.67 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -4.063 | 0.34 | air | asphere |
| 4 | 5.307 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.253 | 0.5 | air | asphere |
| 6 | 5.575 | 0.61 | 1.5447 / 56.2 | element 3, asphere |
| 7 | infinity | 0.72 | air | asphere |
| 8 | -2.71 | 1.12 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.338 | 0.05 | air | asphere |
| 10 | 3.628 | 0.99 | 1.583 / 30 | element 5, asphere |
| 11 | 1.321 | 0.83 | air | asphere |
| 12 | infinity | 0.48 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.801123 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -30 | -2.1046E-02 | -5.9261E-03 | -2.5609E-03 | -3.1303E-03 | 2.8389E-03 | -9.3068E-04 |
| 3 | 7.6859 | 1.6319E-03 | -5.8503E-03 | 4.1599E-03 | -1.4967E-03 | -9.8328E-04 | 1.1189E-03 |
| 4 | 2.9008 | -4.0187E-02 | 2.2047E-02 | -9.4282E-03 | -1.0801E-03 | 2.143E-03 | -4.5436E-04 |
| 5 | -6.1508 | -7.5627E-03 | 1.251E-02 | -6.7476E-03 | 2.4239E-04 | 6.6842E-04 | -1.3584E-04 |
| 6 | -30 | -1.4877E-02 | -2.732E-04 | -3.3863E-04 | 1.0124E-03 | -1.3701E-04 | -5.9364E-06 |
| 7 | 30 | -2.2175E-02 | 2.9966E-03 | -5.2952E-04 | -3.5092E-05 | 2.6557E-04 | -4.4412E-05 |
| 8 | -0.35482 | 1.6556E-02 | -2.1707E-03 | 1.2279E-03 | 1.1271E-04 | -5.8785E-05 | 3.7705E-06 |
| 9 | -3.0815 | -3.507E-02 | 8.5999E-03 | -1.1712E-03 | 1.3724E-04 | 6.5754E-06 | -1.3827E-06 |
| 10 | -6.5419 | -2.454E-02 | 2.4743E-03 | -1.4964E-04 | -3.9197E-05 | 7.8227E-06 | -3.4789E-07 |
| 11 | -4.7059 | -1.7153E-02 | 2.3176E-03 | -3.2126E-04 | 2.7414E-05 | -1.3129E-06 | 2.7412E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 3.9 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
