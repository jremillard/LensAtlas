# Wide-angle lens, 7 elements, 4.305 mm, f/2.04

- lens: US12800883B2/table-1
- source: US12800883B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.305
- f_number: 2.04
- half_field_deg: 69.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 4 aspheric surfaces. The focal length is 4.305 mm at f/2.04, with a half field of
69.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.734 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 4.408 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.408 | air | printed place of the stop |
| 2 | 40 | 0.7 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 2.718 | 1.971 | air | 2 in the patent |
| 4 | -8.012 | 1.003 | 1.81 / 41 | 3 in the patent, element 2, asphere |
| 5 | -55.631 | 0.634 | air | 4 in the patent, asphere |
| 6 | 10.737 | 1.517 | 1.7725 / 49.61 | 5 in the patent, element 3 |
| 7 | -8.392 | 0.48 | air | 6 in the patent |
| 8 | 28.93 | 1.45 | 1.5891 / 61.25 | 7 in the patent, element 4 |
| 9 | -9.045 | 0.08 | air | 8 in the patent |
| 10 | 6.796 | 2.806 | 1.5928 / 68.35 | 9 in the patent, element 5 |
| 11 | -3.639 | 0 | air | 10 in the patent |
| 12 | -3.639 | 0.5 | 1.7847 / 25.72 | 11 in the patent, element 6 |
| 13 | 29.397 | 1.486 | air | 12 in the patent |
| 14 | -181.63 | 2.373 | 1.5891 / 61.16 | 13 in the patent, element 7, asphere |
| 15 | -18.596 | 0.055 | air | 14 in the patent, asphere |
| 16 | infinity | 0.7 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 2.245 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.1731 | -1.0015E-02 | -9.1127E-04 | 1.4537E-03 | -1.1263E-03 | 5.3196E-04 | -1.5055E-04 | 2.378E-05 |
| 5 | 0.78331 | -6.1139E-03 | -8.3667E-04 | 1.8657E-03 | -1.4834E-03 | 7.1218E-04 | -2.0774E-04 | 3.5556E-05 |
| 14 | 295.72 | -8.5815E-03 | 4.2307E-04 | -4.2805E-04 | 1.5973E-04 | -3.5852E-05 | 4.7089E-06 | -3.4922E-07 |
| 15 | 7.5303 | -5.1172E-03 | 2.2229E-04 | -1.7534E-04 | 7.3433E-05 | -1.7955E-05 | 2.7517E-06 | -2.6737E-07 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 4 | -1.7757E-06 | 3.7314E-08 | 0 |
| 5 | -3.2405E-06 | 1.1954E-07 | 0 |
| 14 | 1.3588E-08 | -2.0815E-10 | 0 |
| 15 | 1.5989E-08 | -5.3614E-10 | 7.7115E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.305 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.969 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.615 | mm | 0.0929 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.293 | mm | 0.0503 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.829 | mm | 0.0946 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.432 | mm | 0.0355 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.071 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 34.872 | mm | 0.279 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 69.8 deg | 4.45 | mm | 0.089 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is 0.734 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 4.408 leads there. At half to two thirds of the field the
  light spot is now 2.4 micrometers (rms radius); before, the light did not get through.
