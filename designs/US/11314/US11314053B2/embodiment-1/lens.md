# Miniature camera lens, 6 elements, 3.785 mm, f/2.02

- lens: US11314053B2/embodiment-1
- source: US11314053B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.785
- f_number: 2.02
- half_field_deg: 40.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.785 mm at f/2.02, with a half field
of 40.54 degrees.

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
- Half field: 40.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.179 | 0.41 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -48.377 | 0.02 | air | 2 in the patent, asphere |
| 4 | 92.381 | 0.442 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -50.596 | 0.204 | air | 4 in the patent, asphere |
| 6 | 4.029 | 0.215 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.193 | 0.279 | air | 6 in the patent, asphere |
| 8 | 13.078 | 0.315 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.447 | 0.324 | air | 8 in the patent, asphere |
| 10 | -7.318 | 0.616 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.159 | 0.473 | air | 10 in the patent, asphere |
| 12 | -13.581 | 0.452 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.44 | 0.762 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.015306 | -5.0107E-02 | -1.1688E-01 | 7.2057E-02 | 1.0029E-01 | -5.8201E-01 | 7.1845E-01 | -2.7853E-01 |
| 3 | 0 | -3.9277E-02 | -1.5367E-02 | -3.4912E-02 | 2.6533E-02 | -3.1267E-03 | 0 | 0 |
| 4 | 0 | 7.7058E-02 | 5.1828E-02 | -8.8716E-03 | 1.0068E-02 | 5.7554E-03 | -2.3476E-02 | 1.2023E-02 |
| 5 | 0 | 1.6834E-02 | -2.5342E-02 | 2.1221E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.5037E-01 | -1.6804E-02 | 9.2854E-03 | 1.1144E-02 | 1.3768E-02 | 2.3287E-02 | -2.711E-02 |
| 7 | -10.158 | -5.7771E-03 | -3.1459E-02 | 3.5149E-02 | 1.8366E-03 | 1.9528E-03 | 1.4313E-04 | -1.4768E-03 |
| 8 | 0 | -1.4585E-01 | 9.4049E-02 | 4.0996E-03 | -2.731E-02 | -1.1007E-02 | 1.7755E-02 | -3.9572E-03 |
| 9 | 0 | -1.6033E-01 | 4.6297E-02 | 5.4223E-03 | -5.0564E-03 | -4.2915E-03 | 1.006E-03 | 1.014E-03 |
| 10 | -77.774 | -5.343E-02 | -3.3405E-02 | 1.8753E-02 | -2.4942E-04 | -3.9191E-03 | -1.9723E-04 | 6.3945E-04 |
| 11 | -3.4226 | -5.6114E-02 | 2.0974E-02 | -2.2112E-03 | -1.2657E-03 | 5.3773E-04 | 3.5823E-04 | -1.3872E-04 |
| 12 | 0 | -3.5418E-02 | 8.2017E-03 | -6.581E-04 | 3.077E-05 | -1.3167E-06 | -1.006E-07 | 1.4104E-08 |
| 13 | -7.5053 | -3.2078E-02 | 5.692E-03 | -7.8135E-04 | 3.6277E-05 | -3.3278E-07 | -7.8531E-08 | 1.3663E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.785 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.54 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
