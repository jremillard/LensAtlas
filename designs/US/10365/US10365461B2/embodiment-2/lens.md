# Miniature camera lens, 7 elements, 3.875 mm, f/2.18

- lens: US10365461B2/embodiment-2
- source: US10365461B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.875
- f_number: 2.18
- half_field_deg: 37.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.875 mm at f/2.18, with a half field of
37.41 degrees.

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
- Half field: 37.415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop in the patent, stop |
| 2 | -7.688 | 0.23 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | -15.374 | 0.025 | air | 2 in the patent, asphere |
| 4 | 2.054 | 0.535 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -11.933 | 0.473 | air | 4 in the patent, asphere |
| 6 | 34.828 | 0.22 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | 4.675 | 0.14 | air | 6 in the patent, asphere |
| 8 | -18.387 | 0.29 | 1.8211 / 24.06 | 7 in the patent, element 4, asphere |
| 9 | -25.589 | 0.504 | air | 8 in the patent, asphere |
| 10 | -1.986 | 0.5 | 1.8208 / 42.71 | 9 in the patent, element 5, asphere |
| 11 | -1.186 | 0.03 | air | 10 in the patent, asphere |
| 12 | 7.771 | 0.57 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.264 | 0.05 | air | 12 in the patent, asphere |
| 14 | 2.316 | 0.284 | 1.6713 / 19.24 | 13 in the patent, element 7, asphere |
| 15 | 1.14 | 0.941 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.9491E-03 | 7.2634E-03 | 3.5746E-03 | -5.4906E-02 | 4.3537E-02 | -6.199E-03 | 0 |
| 3 | 0 | 4.43E-02 | -4.7571E-02 | 1.7519E-02 | -2.7208E-02 | 9.0231E-03 | 1.8672E-02 | -1.2128E-02 |
| 4 | 0.80469 | 3.6274E-02 | -8.1017E-02 | 7.4373E-02 | -4.1852E-02 | -3.2047E-03 | 1.394E-02 | -6.8674E-03 |
| 5 | 0 | -4.4531E-02 | 3.6767E-02 | -1.7709E-02 | 3.5754E-03 | 1.0006E-02 | -8.2251E-03 | -3.5433E-03 |
| 6 | 0 | -1.1071E-01 | -4.5163E-02 | 5.6782E-02 | -2.0237E-03 | 2.1363E-03 | -2.4863E-03 | -5.5841E-04 |
| 7 | 0 | -2.3289E-02 | -1.9108E-03 | 1.4913E-02 | -7.3005E-03 | -8.7538E-03 | 1.6229E-03 | 6.4676E-04 |
| 8 | 0 | -1.5786E-02 | 5.3552E-02 | 5.886E-03 | -2.136E-02 | 3.6608E-03 | -3.3719E-04 | 0 |
| 9 | 0 | -5.9091E-02 | 3.6672E-02 | -8.9496E-03 | 1.1181E-02 | -3.1098E-04 | 0 | 0 |
| 10 | -0.0065259 | 2.8285E-02 | 1.6043E-02 | -3.6893E-03 | -3.5342E-04 | 1.6413E-04 | 0 | 0 |
| 11 | -3.4369 | -6.0974E-02 | 4.2055E-02 | -3.7914E-03 | -4.2195E-04 | -1.9146E-04 | -3.9276E-05 | 0 |
| 12 | 5.3906 | 1.8958E-04 | -1.173E-03 | -6.145E-05 | 1.4193E-05 | 0 | 0 | 0 |
| 13 | -1.9334 | -1.2867E-02 | -1.0888E-03 | 1.9033E-04 | -9.2312E-05 | 7.9885E-06 | 1.8286E-06 | -2.0856E-07 |
| 14 | -4.1896 | -4.1511E-02 | 4.484E-03 | -2.0954E-04 | 1.9072E-05 | 2.2817E-06 | -2.3588E-07 | -4.2284E-08 |
| 15 | -4.9481 | -3.1621E-02 | 3.7375E-03 | -1.9557E-05 | -1.5915E-05 | 3.894E-07 | 5.3951E-08 | -1.3554E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.875 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.331 | mm | 0.187 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.307 | mm | 0.0265 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -80.441 | mm | 0.644 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.784 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -33.016 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.669 | mm | 0.0294 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.415 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -23.5345), `f_element7` (calculated -3.70367): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
