# Miniature camera lens, 5 elements, 3.013 mm, f/2.25

- lens: US11480759B2/embodiment-1
- source: US11480759B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.013
- f_number: 2.25
- half_field_deg: 43.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.013 mm at f/2.25, with a half field
of 43.26 degrees.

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
- Half field: 43.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.196 | air | stop in the patent, stop |
| 2 | 1.004 | 0.428 | 1.5462 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.563 | 0.047 | air | 2 in the patent, asphere |
| 4 | -14.557 | 0.21 | 1.6668 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 9.327 | 0.21 | air | 4 in the patent, asphere |
| 6 | 6.809 | 0.21 | 1.6668 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 5.559 | 0.389 | air | 6 in the patent, asphere |
| 8 | -4.083 | 0.579 | 1.5462 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.881 | 0.196 | air | 8 in the patent, asphere |
| 10 | -2.398 | 0.336 | 1.5456 / 56.03 | 9 in the patent, element 5, asphere |
| 11 | 1.322 | 0.279 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.16 | 11 in the patent |
| 13 | infinity | 0.396 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.070459 | -1.2258E-01 | 1.5336E+00 | -1.1623E+01 | 4.7446E+01 | -1.1185E+02 | 1.3868E+02 | -7.4147E+01 |
| 3 | 17.244 | -3.4452E-01 | 6.2577E-01 | -6.7952E+00 | 3.5062E+01 | -8.0008E+01 | 7.0934E+01 | -1.4236E+01 |
| 4 | 503.08 | -2.3041E-02 | -1.6195E+00 | 2.5046E+01 | -1.4877E+02 | 5.022E+02 | -8.8868E+02 | 6.3791E+02 |
| 5 | -115.74 | 1.5988E-01 | -9.3752E-01 | 1.9393E+01 | -1.171E+02 | 3.9638E+02 | -7.0635E+02 | 5.1242E+02 |
| 6 | 65.023 | -3.6714E-01 | -1.4289E+00 | 1.3915E+01 | -7.1E+01 | 1.9269E+02 | -2.5751E+02 | 1.1633E+02 |
| 7 | 0.92237 | -2.7929E-01 | -1.5361E-01 | 1.6559E+00 | -6.5342E+00 | 1.4457E+01 | -1.6154E+01 | 7.1283E+00 |
| 8 | 9.2392 | -1.1651E-01 | -5.378E-03 | 2.5248E-02 | 3.2414E-03 | -3.8625E-01 | 5.5687E-01 | -2.0013E-01 |
| 9 | -0.7822 | 2.8001E-01 | -4.489E-01 | 7.0999E-01 | -5.6074E-01 | 2.3803E-01 | -5.5036E-02 | 5.8066E-03 |
| 10 | -2.385 | -3.1058E-01 | 4.1042E-01 | -2.3971E-01 | 8.0274E-02 | -1.5785E-02 | 1.6993E-03 | -7.746E-05 |
| 11 | -13.821 | -1.7837E-01 | 1.4309E-01 | -8.0089E-02 | 2.774E-02 | -5.8893E-03 | 6.9869E-04 | -3.4764E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.013 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.255 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
