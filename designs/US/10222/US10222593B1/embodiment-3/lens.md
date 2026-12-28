# Miniature camera lens, 6 elements, 3.764 mm, f/2.18

- lens: US10222593B1/embodiment-3
- source: US10222593B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.764
- f_number: 2.18
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.764 mm at f/2.18, with a half field of
38.23 degrees.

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
- Half field: 38.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 3.407 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.336 | 0.042 | air | 2 in the patent, asphere |
| 4 | 0.978 | 0.28 | 1.5533 / 71.68 | 3 in the patent, element 2, asphere |
| 5 | 2.203 | 0.271 | air | 4 in the patent, asphere |
| 6 | 1.789 | 0.23 | 1.8052 / 25.46 | 5 in the patent, element 3, asphere |
| 7 | 1.43 | 0.211 | air | 6 in the patent, asphere |
| 8 | 7.141 | 0.731 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.872 | 0.676 | air | 8 in the patent, asphere |
| 10 | -2.078 | 0.354 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -4.041 | 0.313 | air | 10 in the patent, asphere |
| 12 | 1.235 | 0.615 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.028 | 0.536 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.8016 | -3.5418E-02 | 5.4881E-02 | 3.9702E-02 | 3.6116E-02 | -1.953E-01 | 1.9436E-01 | -4.3876E-02 |
| 3 | -6.9762 | -3.2337E-01 | 2.6575E-01 | 3.1969E-01 | -4.7712E-01 | -6.4835E-02 | 3.6385E-01 | -7.3133E-02 |
| 4 | -0.10013 | -5.1669E-01 | 2.3368E-01 | -2.1222E-01 | -1.7E-01 | 9.3474E-02 | 1.9165E-01 | -2.2846E-01 |
| 5 | 1.6647 | 1.2064E-01 | -3.6899E-01 | 1.1056E-01 | 4.2324E-02 | -9.4184E-03 | -6.6536E-02 | 1.2844E-02 |
| 6 | -0.9934 | -2.4884E-01 | 1.2617E-01 | -4.691E-03 | -2.1623E-03 | -6.5842E-03 | -1.7726E-03 | 1.1109E-03 |
| 7 | -0.78253 | -2.8882E-01 | 1.8527E-01 | -5.2217E-02 | 6.4576E-04 | -2.2735E-03 | 3.9314E-03 | -9.5036E-04 |
| 8 | -11.816 | -1.4706E-02 | -6.9127E-04 | 3.5497E-02 | -1.3923E-02 | -6.357E-03 | 2.22E-03 | 7.546E-04 |
| 9 | -1.007 | -5.3649E-03 | -1.6938E-02 | 1.4825E-02 | 3.4814E-03 | -4.1806E-04 | 1.4536E-04 | -9.3055E-05 |
| 10 | -20.536 | -2.8233E-02 | 6.5484E-03 | 6.7617E-04 | 9.3281E-04 | 1.6309E-04 | -1.4494E-04 | 8.7382E-06 |
| 11 | 1.1113 | 3.0556E-02 | -1.1149E-02 | 4.7126E-03 | -1.134E-04 | 3.0577E-05 | 3.9004E-05 | -1.5528E-05 |
| 12 | -5.4389 | -9.85E-02 | 1.7295E-02 | -3.0053E-03 | 1.0964E-04 | 7.1989E-05 | 1.4961E-05 | -3.5491E-06 |
| 13 | -3.6846 | -5.7679E-02 | 1.3089E-02 | -2.0803E-03 | 9.7619E-05 | 1.5664E-05 | -2.2339E-06 | 6.7198E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.764 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.23 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
