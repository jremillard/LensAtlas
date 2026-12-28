# Miniature camera lens, 7 elements, 6.836 mm, f/1.75

- lens: US11237367B2/embodiment-2
- source: US11237367B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.836
- f_number: 1.75
- half_field_deg: 40.68
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solution Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.836 mm at f/1.75, with a half field
of 40.68 degrees.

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
- Half field: 40.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.887 | air | stop in the patent, stop |
| 2 | 2.56 | 1.036 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 12.98 | 0.085 | air | 2 in the patent, asphere |
| 4 | 14.919 | 0.24 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.401 | 0.529 | air | 4 in the patent, asphere |
| 6 | 25.559 | 0.311 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 16.636 | 0.217 | air | 6 in the patent, asphere |
| 8 | 130.188 | 0.609 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -19.289 | 0.617 | air | 8 in the patent, asphere |
| 10 | 4.865 | 0.44 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 4.251 | 0.53 | air | 10 in the patent, asphere |
| 12 | 3.965 | 0.595 | 1.545 / 55.81 | 11 in the patent, element 6, asphere |
| 13 | 17.467 | 0.977 | air | 12 in the patent, asphere |
| 14 | -18.088 | 0.565 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 3.766 | 0.305 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5163 / 64.14 | 15 in the patent |
| 17 | infinity | 0.634 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.5658E-04 | 2.5608E-03 | -3.53E-03 | 3.7462E-03 | -2.6415E-03 | 1.1824E-03 | -3.1947E-04 |
| 3 | 0 | 9.4766E-03 | -2.0859E-02 | 3.0753E-02 | -2.9463E-02 | 1.8201E-02 | -7.1431E-03 | 1.7165E-03 |
| 4 | 0 | 2.3205E-02 | -2.9973E-02 | 4.7302E-02 | -4.9733E-02 | 3.4105E-02 | -1.485E-02 | 3.9583E-03 |
| 5 | 0 | 2.1218E-02 | -8.9271E-03 | 1.4386E-02 | -1.3079E-02 | 7.513E-03 | -2.0427E-03 | 4.5983E-06 |
| 6 | 0 | -1.8728E-02 | 3.2219E-03 | -1.4516E-02 | 2.4826E-02 | -2.3396E-02 | 1.3679E-02 | -4.8463E-03 |
| 7 | 0 | -2.2629E-02 | 3.4807E-03 | -8.1608E-03 | 8.2613E-03 | -4.7758E-03 | 2.2E-03 | -7.6731E-04 |
| 8 | 0 | -1.9356E-02 | 1.5432E-02 | -3.7395E-02 | 4.4814E-02 | -3.4576E-02 | 1.72E-02 | -5.2499E-03 |
| 9 | 0 | -2.0594E-02 | 5.7437E-03 | -3.4074E-03 | -4.9727E-04 | 1.3072E-03 | -6.6694E-04 | 1.732E-04 |
| 10 | 0 | -4.8893E-02 | 1.9487E-02 | -5.0754E-03 | -6.2598E-04 | 9.2043E-04 | -3.1143E-04 | 5.4236E-05 |
| 11 | 0 | -6.1779E-02 | 1.9849E-02 | -3.8908E-03 | -3.0543E-04 | 3.6669E-04 | -8.6899E-05 | 1.0078E-05 |
| 12 | -1 | -8.9863E-03 | -1.0718E-02 | 6.812E-03 | -2.5014E-03 | 5.7826E-04 | -9.0428E-05 | 9.1798E-06 |
| 13 | 0 | 1.3967E-02 | -1.4708E-02 | 5.7302E-03 | -1.3582E-03 | 1.9098E-04 | -1.605E-05 | 7.9396E-07 |
| 14 | 0 | -5.6631E-02 | 2.9557E-03 | 1.6589E-03 | -3.4845E-04 | 3.3016E-05 | -1.7982E-06 | 5.7978E-08 |
| 15 | -0.41307 | -5.5459E-02 | 9.2598E-03 | -1.278E-03 | 1.4682E-04 | -1.3123E-05 | 8.0912E-07 | -3.1204E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.7266E-05 | -2.9399E-06 |
| 3 | -2.2991E-04 | 1.3114E-05 |
| 4 | -5.8812E-04 | 3.7211E-05 |
| 5 | 1.2957E-04 | -2.0697E-05 |
| 6 | 9.577E-04 | -8.0993E-05 |
| 7 | 1.6973E-04 | -1.6556E-05 |
| 8 | 8.8878E-04 | -6.3402E-05 |
| 9 | -2.4043E-05 | 1.4249E-06 |
| 10 | -5.0043E-06 | 1.9341E-07 |
| 11 | -5.9379E-07 | 1.4237E-08 |
| 12 | -5.2839E-07 | 1.2808E-08 |
| 13 | -2.1265E-08 | 2.3552E-10 |
| 14 | -1.0306E-09 | 7.7833E-12 |
| 15 | 6.6773E-10 | -6.0089E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.836 | mm | 0.0273 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.68 deg | 6.016 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
