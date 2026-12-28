# Miniature camera lens, 7 elements, 4.07 mm, f/1.78

- lens: US10451847B2/embodiment-2
- source: US10451847B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 1.78
- half_field_deg: 40.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.07 mm at f/1.78, with a half field of
40.03 degrees.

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
- Half field: 40.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.266 | air | stop in the patent, stop |
| 2 | 2.304 | 0.623 | 1.747 / 55.37 | 1 in the patent, element 1, asphere |
| 3 | 4.857 | 0.069 | air | 2 in the patent, asphere |
| 4 | 4.065 | 0.285 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 3.265 | 0.46 | air | 4 in the patent, asphere |
| 6 | -4.849 | 0.21 | 1.7976 / 22.68 | 5 in the patent, element 3, asphere |
| 7 | -6.946 | 0.037 | air | 6 in the patent, asphere |
| 8 | 10.023 | 0.528 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -21.605 | 0.378 | air | 8 in the patent, asphere |
| 10 | -33.852 | 0.86 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.338 | 0.04 | air | 10 in the patent, asphere |
| 12 | -6.737 | 0.342 | 1.5855 / 29.91 | 11 in the patent, element 6, asphere |
| 13 | 41.56 | 0.408 | air | 12 in the patent, asphere |
| 14 | -6.358 | 0.311 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.992 | 0.5 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.257 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34756 | 5.977E-03 | 5.0129E-03 | -1.5523E-03 | 7.4733E-04 | 5.5604E-04 | -1.2283E-04 | -3.5839E-06 |
| 3 | -56.681 | 7.0091E-03 | -4.1679E-03 | 2.9714E-03 | 1.4619E-03 | -1.0514E-03 | 3.8858E-04 | 3.3604E-04 |
| 4 | -31.825 | -2.604E-02 | 4.381E-04 | 5.4784E-03 | -2.9038E-03 | 2.1631E-03 | 5.811E-04 | -3.3277E-04 |
| 5 | -4.7993 | -8.0153E-03 | -1.0782E-02 | -2.7367E-04 | -3.5337E-03 | -1.9397E-03 | -1.6238E-03 | -2.9614E-04 |
| 6 | 15.231 | -2.1352E-02 | -4.67E-02 | -2.5889E-02 | 2.7269E-03 | 4.0399E-03 | -6.2367E-03 | 9.6607E-03 |
| 7 | 28.022 | -1.6334E-02 | -3.8672E-02 | -1.3736E-03 | 7.0403E-03 | 4.7815E-03 | 1.8764E-03 | -7.4854E-04 |
| 8 | 18.137 | -5.5474E-02 | 1.3385E-02 | 3.3996E-03 | 5.5316E-05 | -2.0056E-05 | 7.9601E-05 | -5.5123E-06 |
| 9 | 100.01 | -6.6638E-02 | 3.2764E-03 | 8.211E-04 | -1.0262E-03 | -3.4201E-04 | 1.8754E-04 | 2.2177E-04 |
| 10 | -99.813 | -3.7189E-02 | 9.9928E-04 | -4.5182E-05 | -1.3781E-03 | 2.4379E-05 | 6.9682E-05 | 1.9075E-06 |
| 11 | -3.5491 | -3.9787E-02 | 1.7747E-02 | -9.2347E-04 | -4.246E-04 | -2.8175E-05 | 1.0146E-05 | -8.759E-07 |
| 12 | 2.8532 | -1.7974E-02 | 8.2291E-04 | 5.1536E-04 | -1.5331E-05 | -4.3646E-05 | -1.0985E-06 | 1.2004E-06 |
| 13 | 34.524 | -6.7916E-03 | -9.9331E-05 | 6.1281E-05 | 8.6937E-06 | -9.7472E-07 | -1.9539E-07 | 2.237E-08 |
| 14 | 1.3832 | -3.9051E-03 | 2.1603E-03 | 1.6283E-05 | -1.3833E-05 | -7.3331E-07 | 1.3796E-08 | 7.1689E-09 |
| 15 | -9.9321 | -2.5208E-02 | 3.9608E-03 | -5.1545E-04 | 2.014E-05 | 1.3711E-06 | 3.9084E-08 | -1.3941E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.288 | mm | 0.0423 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.352 | mm | 0.235 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.863 | mm | 0.167 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.605 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.569 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.798 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.786 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.03 deg | 3.475 | mm | 0.0695 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element2` (calculated -29.6492), `f_element3` (calculated -21.0738): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
