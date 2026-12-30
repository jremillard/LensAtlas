# Wide-angle lens, 7 elements, 6.234 mm, f/1.65

- lens: US12687701B2/embodiment-1
- source: US12687701B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.234
- f_number: 1.65
- half_field_deg: 50.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 6 aspheric surfaces. The focal length is 6.234 mm at f/1.65, with a half field of
50.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.88 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 6.424 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -6.424 | air | printed place of the stop |
| 2 | -16.023 | 0.7 | 1.7738 / 47.17 | 1 in the patent, element 1, asphere |
| 3 | 12.132 | 2.61 | air | 2 in the patent, asphere |
| 4 | -5.645 | 3.994 | 1.497 / 81.59 | 3 in the patent, element 2 |
| 5 | -7.421 | 0.067 | air | 4 in the patent |
| 6 | 13.942 | 3.843 | 1.6131 / 60.61 | 5 in the patent, element 3 |
| 7 | -14.861 | 2.623 | air | 6 in the patent |
| 8 | 11.429 | 5.7 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -7 | 0 | air | 8 in the patent |
| 10 | -7 | 0.5 | 1.7283 / 28.31 | 9 in the patent, element 5 |
| 11 | 19 | 0.08 | air | 10 in the patent |
| 12 | 22.062 | 3.312 | 1.5831 / 59.46 | 11 in the patent, element 6, asphere |
| 13 | -6.626 | 0.08 | air | 12 in the patent, asphere |
| 14 | 4.799 | 0.919 | 1.8514 / 40.07 | 13 in the patent, element 7, asphere |
| 15 | 3.587 | 3.2 | air | 14 in the patent, asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 1.425 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -26.508 | 7.3873E-03 | -9.7626E-04 | 9.053E-05 | -5.6111E-06 | 2.1119E-07 | -4.2039E-09 | 3.1717E-11 |
| 3 | -33.244 | 1.1392E-02 | -7.9261E-04 | -3.9574E-05 | 2.3133E-05 | -2.9773E-06 | 1.7494E-07 | -3.9969E-09 |
| 12 | 0.54548 | 1.2602E-03 | -9.1271E-05 | 5.31E-06 | -1.8663E-07 | 4.4992E-09 | -6.4473E-11 | 3.4925E-13 |
| 13 | -4.0285 | 1.411E-03 | -4.9707E-05 | -1.8127E-06 | 3.0164E-07 | -1.1068E-08 | 1.6307E-10 | -8.6158E-13 |
| 14 | -0.94302 | -7.0411E-03 | 5.2464E-04 | -3.6688E-05 | 1.7681E-06 | -4.6739E-08 | 5.5099E-10 | -1.5478E-12 |
| 15 | -3.9032 | -4.143E-03 | 4.0329E-04 | -3.0499E-05 | 1.4832E-06 | -3.7018E-08 | 3.3935E-10 | 6.4261E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.234 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.793 | mm | 0.0703 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -187.901 | mm | 1.5 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.323 | mm | 0.0986 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.715 | mm | 0.0777 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.923 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.1 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -25.536 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.845 deg | 5.139 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.88 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 6.424 leads there. At half to two thirds of the field the
  light spot is now 2.4 micrometers (rms radius); before, it was 303.
