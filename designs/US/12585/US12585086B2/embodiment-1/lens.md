# Camera lens, 4 elements, 11.344 mm, f/5.17

- lens: US12585086B2/embodiment-1
- source: US12585086B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.344
- f_number: 5.17
- half_field_deg: 28.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 4 aspheric surfaces. The focal length is 11.344 mm at f/5.17, with a half field of
28.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.02 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 9.554 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.085 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -9.554 | air | printed place of the stop |
| 2 | 3.8 | 1.534 | 1.4969 / 81.52 | 1 in the patent, element 1, asphere |
| 3 | 2.553 | 11.074 | air | 2 in the patent, asphere |
| 4 | 11.293 | 1.824 | 1.6192 / 63.85 | 3 in the patent, element 2, asphere |
| 5 | -7.641 | 0.862 | air | 4 in the patent, asphere |
| 6 | -22.804 | 1.893 | 1.804 / 76.62 | 5 in the patent, element 3 |
| 7 | -6.117 | 0 | air | 6 in the patent |
| 8 | -6.117 | 2.998 | 1.6989 / 30.05 | 7 in the patent, element 4 |
| 9 | 24.974 | 8.834 | air | 8 in the patent |
| 10 | infinity | 0.9 | 1.5168 / 64.21 | 9 in the patent |
| 11 | infinity | 0.081 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.53067 | -1.5941E-03 | 8.5255E-06 | -1.3595E-05 | 7.5269E-07 | -1.7538E-08 | 1.1111E-10 |
| 3 | -0.61143 | -2.7294E-03 | 5.0415E-05 | -7.0192E-05 | 6.1402E-06 | -2.5268E-07 | 2.212E-09 |
| 4 | -1.7096 | -1.7174E-04 | 9.6406E-06 | 7.1006E-09 | 5.4168E-07 | -9.3055E-08 | 5.7578E-09 |
| 5 | -3.1265 | -4.0643E-04 | 3.9021E-05 | -8.1945E-06 | 1.9513E-06 | -2.08E-07 | 9.1076E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.344 | mm | 0.0454 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.45 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.621 | mm | 0.061 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.857 | mm | 0.0789 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.085 deg | 5.145 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 8.02 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 9.554 leads there.
