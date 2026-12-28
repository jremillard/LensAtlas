# Miniature camera lens, 3 elements, 2.271 mm, f/2.2

- lens: US11209619B2/embodiment-2
- source: US11209619B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.271
- f_number: 2.2
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.271 mm at f/2.2, with a half field of
38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 1.194 | 0.454 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 45.638 | 0.301 | air | 2 in the patent, asphere |
| 4 | -0.862 | 0.179 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.231 | 0.401 | air | 4 in the patent, asphere |
| 6 | 1.041 | 0.58 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 1.272 | 0.606 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.176 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -32.659 | 2.0112E+00 | -1.6453E+01 | 1.1427E+02 | -5.9054E+02 | 1.9429E+03 | -3.6362E+03 | 2.9379E+03 |
| 3 | -997.58 | -1.0517E+00 | 1.1436E+01 | -1.5109E+02 | 1.1634E+03 | -5.2836E+03 | 1.2943E+04 | -1.3001E+04 |
| 4 | 0.40639 | -1.9336E+00 | 2.104E+01 | -2.1873E+02 | 1.7359E+03 | -7.5581E+03 | 1.7233E+04 | -1.6263E+04 |
| 5 | -0.37765 | -1.1947E+00 | 2.017E+00 | 2.7373E+01 | -1.6681E+02 | 5.5161E+02 | -8.869E+02 | 4.9788E+02 |
| 6 | -6.8258 | -1.7452E-01 | -1.4712E-01 | 4.3071E-01 | -3.4375E-01 | 1.0324E-01 | -1.0289E-03 | -3.2882E-03 |
| 7 | -0.86872 | -3.5402E-01 | 5.7117E-02 | 1.8954E-01 | -2.6466E-01 | 1.6292E-01 | -4.9783E-02 | 5.9886E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.271 | mm | 0.00908 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.7 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
