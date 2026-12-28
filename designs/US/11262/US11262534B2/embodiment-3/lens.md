# Miniature camera lens, 6 elements, 3.544 mm, f/2.4

- lens: US11262534B2/embodiment-3
- source: US11262534B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.544
- f_number: 2.4
- half_field_deg: 41.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.544 mm at f/2.4, with a half field of
41.81 degrees.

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
- Half field: 41.815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.089 | air | stop in the patent, stop |
| 2 | 2.001 | 0.273 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 2.67 | 0.032 | air | 2 in the patent, asphere |
| 4 | 1.948 | 0.423 | 1.5439 / 55.95 | 3 in the patent, element 2, asphere |
| 5 | 11.457 | 0.149 | air | 4 in the patent, asphere |
| 6 | -3.238 | 0.387 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -1.228 | 0.169 | air | 6 in the patent, asphere |
| 8 | -1.118 | 0.319 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -5.849 | 0.134 | air | 8 in the patent, asphere |
| 10 | 66.181 | 0.657 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.961 | 0.719 | air | 10 in the patent, asphere |
| 12 | 5.608 | 0.197 | 1.6397 / 23.53 | 11 in the patent, element 6, asphere |
| 13 | 1.267 | 0.136 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.69 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.1935 | -1.0726E-01 | 6.2172E-02 | -3.4691E-01 | 1.7231E-01 | 2.7118E-01 | 2.0594E-01 | -6.1247E-01 |
| 3 | 0 | -2.5083E-01 | 9.4399E-02 | -9.7762E-02 | 3.3369E-01 | -7.6586E-03 | -2.954E-04 | -8.0204E-04 |
| 4 | 0 | -2.1848E-01 | 2.001E-02 | -4.7454E-03 | 9.8414E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.8183E-01 | -6.4923E-02 | -1.0962E+00 | 2.0781E+00 | -1.0437E+00 | 0 | 0 |
| 6 | 0 | -2.0714E-01 | 9.6021E-02 | -6.4775E-01 | 1.2223E+00 | 1.5435E-01 | -8.7055E-01 | 0 |
| 7 | -0.79797 | 1.3477E-01 | -2.4245E-01 | 1.171E+00 | -2.1788E+00 | 1.6307E+00 | -5.587E-01 | 0 |
| 8 | 0.2853 | 4.4388E-01 | -1.5318E+00 | 5.4823E+00 | -1.028E+01 | 9.0459E+00 | -2.9104E+00 | 0 |
| 9 | 0 | 3.0288E-01 | -2.1625E+00 | 5.0696E+00 | -6.4606E+00 | 4.5138E+00 | -1.5402E+00 | 1.9024E-01 |
| 10 | 0 | 2.6739E-01 | -1.1545E+00 | 2.5863E-01 | 5.1331E+00 | -1.4441E+01 | 2.0676E+01 | -1.7177E+01 |
| 11 | 0.53884 | 2.1117E-01 | -1.7857E-01 | -3.6742E-01 | 1.0803E+00 | -1.3308E+00 | 9.9564E-01 | -4.5566E-01 |
| 12 | 0 | -4.0661E-01 | 9.0177E-02 | 1.2368E-01 | -3.3276E-01 | 3.8625E-01 | -2.3327E-01 | 7.6141E-02 |
| 13 | -3.5726 | -4.0698E-01 | 3.5002E-01 | -2.5246E-01 | 1.3516E-01 | -4.9403E-02 | 1.1829E-02 | -1.7697E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 7.8181E+00 | -1.5105E+00 |
| 11 | 1.1555E-01 | -1.2333E-02 |
| 12 | -1.2702E-02 | 8.441E-04 |
| 13 | 1.4881E-04 | -5.2597E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.544 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.815 deg | 3.2376 | mm | 0.0648 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.30821): the printed height may be that of the image sensor,
  or a rounded field angle.
