# Miniature camera lens, 7 elements, 3.863 mm, f/2.15

- lens: US10422980B2/embodiment-1
- source: US10422980B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.863
- f_number: 2.15
- half_field_deg: 37.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.863 mm at f/2.15, with a half field of
37.52 degrees.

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
- Half field: 37.515 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop in the patent, stop |
| 2 | 1.816 | 0.245 | 1.6509 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 1.282 | 0.103 | air | 2 in the patent, asphere |
| 4 | 1.97 | 0.437 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 13.264 | 0.06 | air | 4 in the patent, asphere |
| 6 | 5.539 | 0.431 | 1.713 / 53.94 | 5 in the patent, element 3, asphere |
| 7 | 41.212 | 0.567 | air | 6 in the patent, asphere |
| 8 | 5.057 | 0.348 | 1.6509 / 21.52 | 7 in the patent, element 4, asphere |
| 9 | 3.991 | 0.516 | air | 8 in the patent, asphere |
| 10 | -4.163 | 0.6 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.942 | 0.03 | air | 10 in the patent, asphere |
| 12 | 16.238 | 0.352 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.953 | 0.03 | air | 12 in the patent, asphere |
| 14 | 1.502 | 0.265 | 1.8211 / 24.06 | 13 in the patent, element 7, asphere |
| 15 | 0.955 | 0.656 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.6198 | -5.2535E-02 | 2.6847E-02 | -5.0916E-03 | -4.1727E-02 | 4.3784E-02 | -9.7889E-03 | 2.4772E-04 |
| 3 | -4.1987 | -9.2813E-03 | -1.5645E-02 | 5.0225E-03 | -2.0802E-03 | -1.6448E-02 | 1.2034E-02 | 6.7308E-03 |
| 4 | -2.2258 | -4.5663E-02 | 2.548E-02 | 8.8328E-03 | -2.5809E-02 | -1.3745E-04 | 6.8388E-03 | -4.1837E-03 |
| 5 | 0 | -4.6991E-02 | 4.2342E-02 | 4.1323E-03 | 1.8491E-02 | -9.0494E-03 | -1.3566E-02 | -1.1223E-03 |
| 6 | 0 | -3.7436E-02 | 2.6585E-02 | 9.1421E-03 | -1.2482E-03 | -9.2799E-04 | 2.3442E-05 | -7.6011E-04 |
| 7 | 0 | -5.0204E-02 | 1.0053E-02 | -1.2391E-02 | 4.7389E-03 | 1.6342E-03 | 8.0897E-04 | 3.3865E-04 |
| 8 | 0 | -1.1722E-01 | 1.0833E-02 | -7.4283E-03 | 7.7307E-03 | -3.4401E-03 | 7.7519E-05 | 5.7002E-04 |
| 9 | 0 | -9.8744E-02 | 1.687E-02 | -4.1019E-03 | 1.0428E-03 | 1.0551E-03 | -3.8149E-04 | -3.5794E-07 |
| 10 | 5.9323 | -6.9506E-04 | 1.946E-02 | -6.1242E-03 | 4.4545E-04 | 2.2082E-04 | 8.8518E-05 | -5.3432E-05 |
| 11 | -3.9276 | -4.7781E-02 | 3.6289E-02 | -3.4231E-03 | -4.6649E-04 | -3.7661E-06 | 3.2452E-05 | -5.9473E-06 |
| 12 | 0 | -1.5599E-02 | 1.4663E-03 | -1.1547E-04 | 2.2234E-06 | -2.2154E-05 | 1.3143E-05 | -1.7107E-06 |
| 13 | -11.775 | -3.5919E-03 | -2.8189E-03 | 2.3959E-04 | 1.4219E-05 | -1.0466E-05 | 2.0239E-07 | 4.4952E-08 |
| 14 | -5.9993 | -2.7896E-02 | 7.4429E-04 | 2.7131E-04 | -6.8399E-06 | -1.6478E-06 | -4.818E-07 | 3.7426E-08 |
| 15 | -5.095 | -3.4284E-02 | 4.3499E-03 | -2.8638E-04 | 9.8593E-06 | 1.2949E-06 | -1.3798E-07 | -1.2982E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.863 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.124 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.251 | mm | 0.034 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.899 | mm | 0.0712 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.11 | mm | 0.265 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.171 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.063 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.515 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element4` (calculated -33.3842): the high-dispersion element comes out about
  1% stronger than printed, as if the patent computed it at another wavelength (about 555 nm) than
  the d-line index.
