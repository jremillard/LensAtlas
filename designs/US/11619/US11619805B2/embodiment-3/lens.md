# Miniature camera lens, 6 elements, 5.475 mm, f/1.9

- lens: US11619805B2/embodiment-3
- source: US11619805B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.475
- f_number: 1.9
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.475 mm at f/1.9, with a half field of
39.3 degrees.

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
- Half field: 39.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.567 | air | stop in the patent, stop |
| 2 | 1.957 | 0.865 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 8.065 | 0.104 | air | 2 in the patent, asphere |
| 4 | 5.201 | 0.25 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.09 | 0.479 | air | 4 in the patent, asphere |
| 6 | 19.698 | 0.4 | 1.5844 / 28.22 | 5 in the patent, element 3, asphere |
| 7 | 15.817 | 0.175 | air | 6 in the patent, asphere |
| 8 | -30.289 | 0.4 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | -24.75 | 0.288 | air | 8 in the patent, asphere |
| 10 | -13.575 | 0.733 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -4.175 | 0.583 | air | 10 in the patent, asphere |
| 12 | 4.213 | 0.972 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.772 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.407 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80105 | 5.7482E-03 | 5.0583E-02 | -1.2894E-01 | 1.9601E-01 | -1.8124E-01 | 1.0447E-01 | -3.7004E-02 |
| 3 | 0 | -7.3446E-02 | 1.6349E-01 | -3.4331E-01 | 5.3155E-01 | -5.4567E-01 | 3.5764E-01 | -1.4373E-01 |
| 4 | 0 | -1.0155E-01 | 2.0769E-01 | -4.1227E-01 | 7.204E-01 | -8.542E-01 | 6.4553E-01 | -2.9725E-01 |
| 5 | 0 | -4.4854E-02 | 1.2758E-01 | -2.9949E-01 | 6.7675E-01 | -9.6576E-01 | 8.6146E-01 | -4.7159E-01 |
| 6 | 0 | -7.5054E-02 | 1.0697E-01 | -3.0844E-01 | 5.9165E-01 | -7.4676E-01 | 5.9704E-01 | -2.8707E-01 |
| 7 | 0 | -1.1282E-01 | 1.0402E-01 | -2.1232E-01 | 2.8551E-01 | -2.3325E-01 | 1.0959E-01 | -2.0563E-02 |
| 8 | 0 | -1.2125E-01 | 9.0208E-02 | -1.403E-01 | 1.7673E-01 | -1.3677E-01 | 7.5523E-02 | -2.8868E-02 |
| 9 | 0 | -9.2959E-02 | 1.0287E-01 | -1.3355E-01 | 1.2881E-01 | -7.7258E-02 | 2.9614E-02 | -7.1836E-03 |
| 10 | 0 | -5.2059E-02 | 7.9568E-02 | -8.3516E-02 | 5.4669E-02 | -2.5141E-02 | 8.1974E-03 | -1.7472E-03 |
| 11 | 0 | -6.1135E-02 | 8.0012E-02 | -5.4296E-02 | 2.4305E-02 | -8.1015E-03 | 2.0109E-03 | -3.364E-04 |
| 12 | -1 | -1.5022E-01 | 7.7525E-02 | -2.9543E-02 | 7.5608E-03 | -1.2495E-03 | 1.3164E-04 | -8.5497E-06 |
| 13 | -6.2811 | -3.8449E-02 | 1.3409E-02 | -3.3995E-03 | 5.7829E-04 | -6.6973E-05 | 5.2104E-06 | -2.6015E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.4477E-03 | -6.6532E-04 |
| 3 | 3.2231E-02 | -3.0948E-03 |
| 4 | 7.6127E-02 | -8.34E-03 |
| 5 | 1.4864E-01 | -2.0862E-02 |
| 6 | 7.5823E-02 | -8.3443E-03 |
| 7 | -2.4578E-03 | 1.0832E-03 |
| 8 | 6.4296E-03 | -6.0803E-04 |
| 9 | 1.0037E-03 | -6.1232E-05 |
| 10 | 2.127E-04 | -1.1072E-05 |
| 11 | 3.2544E-05 | -1.3477E-06 |
| 12 | 3.1226E-07 | -4.9123E-09 |
| 13 | 7.5083E-09 | -9.48E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.475 | mm | 0.0219 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.305 deg | 4.595 | mm | 0.0919 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 4.82316): chief ray at the printed half field gives 4.82 mm,
  not 4.595; table and half field are as printed, probably the patent's data.
