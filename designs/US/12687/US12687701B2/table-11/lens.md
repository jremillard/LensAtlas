# Wide-angle lens, 7 elements, 5.965 mm, f/1.65

- lens: US12687701B2/table-11
- source: US12687701B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.965
- f_number: 1.65
- half_field_deg: 50.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 6 aspheric surfaces. The focal length is 5.965 mm at f/1.65, with a half field of
50.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.715 behind surface 5, as printed in the patent. The patent counts it from the front of
  the first lens: 7.108 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.108 | air | printed place of the stop |
| 2 | -23.367 | 0.896 | 1.7738 / 47.17 | 1 in the patent, element 1, asphere |
| 3 | 12.886 | 2.364 | air | 2 in the patent, asphere |
| 4 | -5.808 | 4.563 | 1.497 / 81.59 | 3 in the patent, element 2 |
| 5 | -7.683 | 0.493 | air | 4 in the patent |
| 6 | 11.386 | 3.241 | 1.6131 / 60.61 | 5 in the patent, element 3 |
| 7 | -18.807 | 1.633 | air | 6 in the patent |
| 8 | 10.027 | 5.907 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -7 | 0 | air | 8 in the patent |
| 10 | -7 | 0.162 | 1.7283 / 28.31 | 9 in the patent, element 5 |
| 11 | 19 | 0.124 | air | 10 in the patent |
| 12 | 24.806 | 2.989 | 1.5831 / 59.46 | 11 in the patent, element 6, asphere |
| 13 | -5.547 | 0.053 | air | 12 in the patent, asphere |
| 14 | 4.802 | 1.062 | 1.8514 / 40.07 | 13 in the patent, element 7, asphere |
| 15 | 2.929 | 2.416 | air | 14 in the patent, asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 0.641 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -47.385 | 7.4702E-03 | -9.7146E-04 | 9.0745E-05 | -5.6103E-06 | 2.1114E-07 | -4.1976E-09 | 3.1864E-11 |
| 3 | -20.943 | 1.1135E-02 | -7.9966E-04 | -4.165E-05 | 2.3135E-05 | -2.9473E-06 | 1.7777E-07 | -4.0571E-09 |
| 12 | -80.759 | 1.0367E-03 | -8.5443E-05 | 5.5987E-06 | -1.7741E-07 | 4.8118E-09 | -4.906E-11 | 1.1546E-12 |
| 13 | -4.2041 | 1.7069E-03 | -3.265E-05 | -1.1058E-06 | 3.2326E-07 | -1.0667E-08 | 1.6901E-10 | 1.4007E-14 |
| 14 | -0.82112 | -6.896E-03 | 5.2943E-04 | -3.653E-05 | 1.7793E-06 | -4.6268E-08 | 5.5543E-10 | -2.6612E-12 |
| 15 | -3.1519 | -3.9913E-03 | 4.0472E-04 | -3.0534E-05 | 1.476E-06 | -3.7311E-08 | 3.4195E-10 | 2.2186E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.965 | mm | 0.0239 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.578 | mm | 0.0846 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -250.627 | mm | 2.01 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.024 | mm | 0.0962 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.355 | mm | 0.0748 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.961 | mm | 0.0557 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.042 | mm | 0.0643 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.89 | mm | 0.0951 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.85 deg | 4.84 | mm | 0.0968 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.715 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 7.108 leads there. At half to two thirds of the field the
  light spot is now 24 micrometers (rms radius); before, the light did not get through.
