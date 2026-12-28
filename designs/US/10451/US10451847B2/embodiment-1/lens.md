# Miniature camera lens, 7 elements, 4.071 mm, f/1.78

- lens: US10451847B2/embodiment-1
- source: US10451847B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.071
- f_number: 1.78
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.071 mm at f/1.78, with a half field of 40
degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.274 | air | stop in the patent, stop |
| 2 | 2.263 | 0.625 | 1.7464 / 55.29 | 1 in the patent, element 1, asphere |
| 3 | 5.224 | 0.07 | air | 2 in the patent, asphere |
| 4 | 4.303 | 0.253 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 3.187 | 0.461 | air | 4 in the patent, asphere |
| 6 | -4.919 | 0.215 | 1.7726 / 21.72 | 5 in the patent, element 3, asphere |
| 7 | -6.884 | 0.041 | air | 6 in the patent, asphere |
| 8 | 9.967 | 0.528 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -20.224 | 0.37 | air | 8 in the patent, asphere |
| 10 | -25.057 | 0.896 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.334 | 0.033 | air | 10 in the patent, asphere |
| 12 | -6.459 | 0.339 | 1.5855 / 29.91 | 11 in the patent, element 6, asphere |
| 13 | 51.73 | 0.392 | air | 12 in the patent, asphere |
| 14 | -6.332 | 0.308 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.946 | 0.5 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.246 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32889 | 6.2454E-03 | 5.2381E-03 | -1.578E-03 | 7.2636E-04 | 5.7473E-04 | -9.6262E-05 | -4.2983E-06 |
| 3 | -57.752 | 6.9856E-03 | -3.8395E-03 | 3.1158E-03 | 1.4144E-03 | -1.1628E-03 | 3.2552E-04 | 4.0859E-04 |
| 4 | -31.035 | -2.6165E-02 | 1.254E-04 | 5.5366E-03 | -2.8986E-03 | 2.1657E-03 | 5.4932E-04 | -4.0283E-04 |
| 5 | -4.5073 | -7.3144E-03 | -1.04E-02 | -2.9337E-04 | -3.88E-03 | -2.4155E-03 | -1.9251E-03 | -2.3805E-04 |
| 6 | 15.256 | -2.0318E-02 | -4.7213E-02 | -2.6261E-02 | 2.709E-03 | 4.1555E-03 | -6.1994E-03 | 9.386E-03 |
| 7 | 27.705 | -1.6404E-02 | -3.8151E-02 | -1.0721E-03 | 7.2121E-03 | 4.9236E-03 | 1.9907E-03 | -6.3659E-04 |
| 8 | 18.788 | -5.531E-02 | 1.3436E-02 | 3.4444E-03 | 7.3472E-05 | -1.7111E-05 | 7.8397E-05 | -7.9649E-06 |
| 9 | 96.656 | -6.6246E-02 | 3.3429E-03 | 8.2234E-04 | -1.0199E-03 | -3.3566E-04 | 1.9091E-04 | 2.2444E-04 |
| 10 | -100 | -3.8586E-02 | 6.521E-04 | -4.8259E-05 | -1.3747E-03 | 2.466E-05 | 7.2587E-05 | 2.3079E-06 |
| 11 | -3.6579 | -3.8632E-02 | 1.7839E-02 | -8.913E-04 | -4.2025E-04 | -2.8141E-05 | 1.0115E-05 | -8.5028E-07 |
| 12 | 3.0671 | -1.7899E-02 | 1.0436E-03 | 5.209E-04 | -1.2829E-05 | -4.4313E-05 | -1.4079E-06 | 1.1797E-06 |
| 13 | -100 | -6.7909E-03 | -8.8157E-05 | 6.186E-05 | 8.7837E-06 | -9.627E-07 | -1.9407E-07 | 2.2628E-08 |
| 14 | 1.4472 | -3.9584E-03 | 2.1521E-03 | 1.8363E-05 | -1.384E-05 | -7.1761E-07 | 1.3466E-08 | 7.0568E-09 |
| 15 | -10.158 | -2.5093E-02 | 3.9035E-03 | -5.1647E-04 | 2.0524E-05 | 1.3945E-06 | 3.8667E-08 | -1.4378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.071 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.884 | mm | 0.0391 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.515 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.18 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.295 | mm | 0.0984 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.587 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.709 | mm | 0.0777 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.734 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.475 | mm | 0.0695 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element2` (calculated -20.7289), `f_element3` (calculated -23.4219): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
