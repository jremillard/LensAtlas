# Wide-angle lens, 7 elements, 4.342 mm, f/2.04

- lens: US12800883B2/table-5
- source: US12800883B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.342
- f_number: 2.04
- half_field_deg: 68.36
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 4 aspheric surfaces. The focal length is 4.342 mm at f/2.04, with a half field of
68.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.971 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 4.642 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.642 | air | printed place of the stop |
| 2 | 31.713 | 0.905 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 2.979 | 1.708 | air | 2 in the patent |
| 4 | -8.044 | 1.058 | 1.81 / 41 | 3 in the patent, element 2, asphere |
| 5 | -72.88 | 1.037 | air | 4 in the patent, asphere |
| 6 | 10.465 | 1.132 | 1.7725 / 49.61 | 5 in the patent, element 3 |
| 7 | -9.011 | 0.976 | air | 6 in the patent |
| 8 | 25.627 | 0.675 | 1.5891 / 61.25 | 7 in the patent, element 4 |
| 9 | -9.851 | 0.162 | air | 8 in the patent |
| 10 | 6.944 | 2.723 | 1.5639 / 60.79 | 9 in the patent, element 5 |
| 11 | -3.733 | 0 | air | 10 in the patent |
| 12 | -3.733 | 0.514 | 1.7847 / 25.72 | 11 in the patent, element 6 |
| 13 | 28.8 | 1.457 | air | 12 in the patent |
| 14 | -63.939 | 2.351 | 1.5891 / 61.16 | 13 in the patent, element 7, asphere |
| 15 | -8.719 | 0.124 | air | 14 in the patent, asphere |
| 16 | infinity | 0.7 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 2.385 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -2.5474 | -7.8801E-03 | -5.0649E-03 | 7.8441E-03 | -6.8856E-03 | 3.4036E-03 | -9.0337E-04 | 1.11E-04 |
| 5 | -69.924 | -6.0269E-03 | 5.1905E-03 | -1.3157E-02 | 1.5778E-02 | -1.0188E-02 | 3.8194E-03 | -8.3388E-04 |
| 14 | -6770.2 | -1.035E-02 | 3.8277E-03 | -2.3766E-03 | 8.7103E-04 | -2.0063E-04 | 2.9093E-05 | -2.5753E-06 |
| 15 | -5.7982 | 1.8607E-04 | -1.663E-03 | 4.4608E-04 | -6.9673E-05 | 5.9909E-06 | -2.0766E-07 | -6.1416E-09 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -2.3393E-06 | -4.3346E-07 |
| 5 | 9.8514E-05 | -4.8742E-06 |
| 14 | 1.2723E-07 | -2.6902E-09 |
| 15 | 7.2531E-10 | -1.6717E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.342 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.196 | mm | 0.0896 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.408 | mm | 0.0513 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.128 | mm | 0.097 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.729 | mm | 0.0378 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.154 | mm | 0.0332 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.82 | mm | 0.135 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 68.365 deg | 4.591 | mm | 0.0918 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is 0.971 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 4.642 leads there. At half to two thirds of the field the
  light spot is now 8.6 micrometers (rms radius); before, the light did not get through.
