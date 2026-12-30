# Wide-angle lens, 7 elements, 5.675 mm, f/1.65

- lens: US12687701B2/embodiment-5
- source: US12687701B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.675
- f_number: 1.65
- half_field_deg: 56.13
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 6 aspheric surfaces. The focal length is 5.675 mm at f/1.65, with a half field of
56.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.181 behind surface 5, as printed in the patent. The patent counts it from the front of
  the first lens: 7.421 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.421 | air | printed place of the stop |
| 2 | -16.261 | 0.76 | 1.7738 / 47.17 | 1 in the patent, element 1, asphere |
| 3 | 6.87 | 1.971 | air | 2 in the patent, asphere |
| 4 | -13.315 | 4.871 | 1.497 / 81.59 | 3 in the patent, element 2 |
| 5 | -10.891 | 0.038 | air | 4 in the patent |
| 6 | 26.516 | 1.345 | 1.6131 / 60.61 | 5 in the patent, element 3 |
| 7 | -8.902 | 3.955 | air | 6 in the patent |
| 8 | 10.841 | 3.61 | 1.5101 / 63.36 | 7 in the patent, element 4 |
| 9 | -7 | 0 | air | 8 in the patent |
| 10 | -7 | 0.137 | 1.7283 / 28.31 | 9 in the patent, element 5 |
| 11 | 19 | 0.168 | air | 10 in the patent |
| 12 | 18.974 | 2.566 | 1.5831 / 59.46 | 11 in the patent, element 6, asphere |
| 13 | -4.872 | 0.11 | air | 12 in the patent, asphere |
| 14 | 9.092 | 1.294 | 1.8514 / 40.07 | 13 in the patent, element 7, asphere |
| 15 | 4.35 | 3.35 | air | 14 in the patent, asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 1.574 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.6698 | 6.4659E-03 | -9.4668E-04 | 9.1422E-05 | -5.6693E-06 | 2.0972E-07 | -4.004E-09 | 2.734E-11 |
| 3 | -7.3809 | 1.0869E-02 | -6.8429E-04 | -4.5316E-05 | 2.2737E-05 | -2.9082E-06 | 1.7348E-07 | -4.1382E-09 |
| 12 | 4.1397 | 1.5291E-03 | -9.6824E-05 | 7.0373E-06 | -3.0574E-07 | 8.4299E-09 | -1.4736E-10 | 1.1642E-12 |
| 13 | -4.8815 | 7.2136E-04 | -1.4165E-05 | -1.2791E-06 | 2.3763E-07 | -1.2215E-08 | 2.1304E-10 | -4.8378E-13 |
| 14 | 0.89244 | -6.8073E-03 | 6.186E-04 | -4.5687E-05 | 2.4238E-06 | -7.7822E-08 | 1.0452E-09 | 1.0308E-12 |
| 15 | -7.0584 | -3.9637E-03 | 5.2172E-04 | -3.7358E-05 | 1.7589E-06 | -2.9893E-08 | -7.5326E-10 | 2.8962E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.675 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.13 | mm | 0.049 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 72.011 | mm | 0.576 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.996 | mm | 0.088 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.926 | mm | 0.0714 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.964 | mm | 0.0557 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.902 | mm | 0.0552 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.152 | mm | 0.0892 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.13 deg | 5.11 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.181 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 7.421 leads there. At half to two thirds of the field the
  light spot is now 3.7 micrometers (rms radius); before, the light did not get through.
