# Miniature camera lens, 6 elements, 4.056 mm, f/2.2

- lens: US10495852B2/embodiment-2
- source: US10495852B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.056
- f_number: 2.2
- half_field_deg: 43.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.056 mm at f/2.2, with a half field of
43.73 degrees.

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
- Half field: 43.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 2.043 | 0.45 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 6.663 | 0.039 | air | 2 in the patent, asphere |
| 4 | 5.261 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.357 | 0.538 | air | 4 in the patent, asphere |
| 6 | -4.849 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 398.332 | 0.053 | air | 6 in the patent, asphere |
| 8 | 3.885 | 0.32 | 1.755 / 52.32 | 7 in the patent, element 4, asphere |
| 9 | 10.634 | 0.682 | air | 8 in the patent, asphere |
| 10 | 21.217 | 0.613 | 1.7292 / 54.68 | 9 in the patent, element 5, asphere |
| 11 | -2.967 | 1.039 | air | 10 in the patent, asphere |
| 12 | -2.058 | 0.21 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.688 | 0.123 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17137 | -4.9031E-03 | -2.0444E-02 | -3.4108E-03 | -8.9752E-03 | -1.9556E-02 | 1.7978E-02 | -6.4356E-03 |
| 3 | -15.027 | -8.2814E-02 | 5.5841E-03 | 1.5037E-02 | -1.3307E-02 | -5.5629E-03 | -3.1767E-03 | 2.3608E-04 |
| 4 | -26.374 | -2.6884E-02 | 3.9877E-02 | 3.0807E-02 | 2.2935E-03 | -9.0656E-03 | -4.1802E-03 | 9.5011E-04 |
| 5 | 0.79727 | 1.2404E-02 | 2.4641E-02 | 1.0204E-02 | 1.125E-03 | 3.4269E-03 | 1.0257E-03 | -3.5814E-03 |
| 6 | 10.957 | -3.8839E-02 | -3.9124E-02 | 5.712E-03 | 1.4883E-02 | -1.3183E-02 | -1.4331E-02 | 1.8811E-02 |
| 7 | 0 | -8.7813E-02 | 1.1588E-02 | 1.0053E-02 | -1.3579E-02 | 6.9696E-03 | -3.083E-03 | 1.7513E-03 |
| 8 | 0.078796 | -9.4758E-02 | 4.41E-02 | -4.6484E-03 | -9.9368E-04 | 4.1556E-04 | 1.5897E-04 | -8.9448E-05 |
| 9 | -2.529 | -5.0327E-02 | 8.8531E-03 | 8.799E-04 | 2.9612E-03 | -5.3459E-04 | 7.7888E-05 | -6.3844E-05 |
| 10 | 4.7341 | -1.0017E-02 | 5.6535E-03 | -2.997E-03 | 3.8365E-04 | 1.3581E-05 | 1.6919E-06 | -8.8299E-07 |
| 11 | -0.23137 | 1.4669E-02 | 5.2836E-03 | -1.8466E-03 | 2.5473E-04 | -6.655E-06 | -9.1624E-07 | 1.3874E-08 |
| 12 | -2.4326 | -4.4425E-02 | 7.5686E-03 | 1.2463E-04 | -6.2064E-05 | -5.277E-06 | 1.3524E-06 | -5.5943E-08 |
| 13 | 3.3943 | -3.7383E-02 | 4.0346E-03 | -2.0783E-04 | 5.8331E-06 | -5.1607E-06 | 7.8961E-07 | -3.8005E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.056 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.73 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
