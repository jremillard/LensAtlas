# Wide-angle lens, 7 elements, 7.003 mm, f/1.65

- lens: US12687701B2/embodiment-3
- source: US12687701B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.003
- f_number: 1.65
- half_field_deg: 49.44
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 6 aspheric surfaces. The focal length is 7.003 mm at f/1.65, with a half field of
49.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.643 behind surface 5, as printed in the patent. The patent counts it from the front of
  the first lens: 5.238 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -5.238 | air | printed place of the stop |
| 2 | -12.177 | 0.459 | 1.7738 / 47.17 | 1 in the patent, element 1, asphere |
| 3 | 12.175 | 2.139 | air | 2 in the patent, asphere |
| 4 | -5.734 | 3.283 | 1.497 / 81.59 | 3 in the patent, element 2 |
| 5 | -7.091 | 0.05 | air | 4 in the patent |
| 6 | 12.423 | 2.303 | 1.6131 / 60.61 | 5 in the patent, element 3 |
| 7 | -24.747 | 4.5 | air | 6 in the patent |
| 8 | 8.445 | 7.477 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -7 | 0 | air | 8 in the patent |
| 10 | -7 | 0.36 | 1.7283 / 28.31 | 9 in the patent, element 5 |
| 11 | 19 | 0.056 | air | 10 in the patent |
| 12 | 11.24 | 3.921 | 1.5831 / 59.46 | 11 in the patent, element 6, asphere |
| 13 | -10.524 | 0.8 | air | 12 in the patent, asphere |
| 14 | 4.084 | 0.655 | 1.8514 / 40.07 | 13 in the patent, element 7, asphere |
| 15 | 3.309 | 2.754 | air | 14 in the patent, asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 0.949 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.1903 | 6.3257E-03 | -9.8208E-04 | 1.0373E-04 | -6.4862E-06 | 2.0725E-07 | -1.8694E-09 | -3.3106E-11 |
| 3 | -1.4695 | 6.588E-03 | -6.8562E-04 | -2.3205E-05 | 2.0334E-05 | -2.7899E-06 | 1.689E-07 | -3.947E-09 |
| 12 | -9.3975 | 1.2339E-03 | -8.3264E-05 | 4.7342E-06 | -2.5647E-07 | 7.717E-09 | -1.2496E-10 | 1.0693E-12 |
| 13 | -3.0514 | 1.8348E-03 | -1.9236E-05 | -3.5781E-06 | 1.9387E-07 | -6.0264E-09 | 1.1212E-10 | -8.2573E-13 |
| 14 | -1.7056 | -6.7283E-03 | 6.1334E-04 | -3.8976E-05 | 1.5488E-06 | -4.128E-08 | 6.7862E-10 | -5.3004E-12 |
| 15 | -3.2312 | -5.1016E-03 | 4.8689E-04 | -3.3914E-05 | 1.3876E-06 | -3.5274E-08 | 5.2358E-10 | -3.6088E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.003 | mm | 0.028 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.773 | mm | 0.0622 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -307.978 | mm | 2.46 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.775 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.158 | mm | 0.0733 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.939 | mm | 0.0555 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.954 | mm | 0.0796 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -33.345 | mm | 0.267 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.44 deg | 4.95 | mm | 0.099 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.643 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 5.238 leads there. At half to two thirds of the field the
  light spot is now 2.3 micrometers (rms radius); before, it was 885.
