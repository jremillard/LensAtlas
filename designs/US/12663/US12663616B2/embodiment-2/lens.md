# Camera lens, 6 elements, 10.076 mm, f/1.83

- lens: US12663616B2/embodiment-2
- source: US12663616B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.076
- f_number: 1.83
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens comprising first
to sixth lenses". It has 6 elements with spherical surfaces only. The focal length is 10.076 mm at
f/1.83, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.169 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 11.38 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -11.38 | air | printed place of the stop |
| 2 | -12.717 | 0.499 | 1.5168 / 64.21 | 1 in the patent, element 1 |
| 3 | 10.867 | 3.503 | air | 2 in the patent |
| 4 | 22.377 | 6.209 | 1.8467 / 23.79 | 3 in the patent, element 2 |
| 5 | -419.197 | 0.05 | air | 4 in the patent |
| 6 | 8.6 | 4.992 | 1.6088 / 58.88 | 5 in the patent, element 3 |
| 7 | -30.146 | 0 | air | 6 in the patent |
| 8 | -30.146 | 1.108 | 1.8467 / 23.79 | 7 in the patent, element 4 |
| 9 | 8.027 | 1.019 | air | 8 in the patent |
| 10 | 70.318 | 0.981 | 1.804 / 46.57 | 9 in the patent, element 5 |
| 11 | -19.344 | 0.008 | air | 10 in the patent |
| 12 | 9.578 | 6.001 | 1.804 / 46.57 | 11 in the patent, element 6 |
| 13 | 75.578 | 3.634 | air | 12 in the patent |
| 14 | infinity | 0.3 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 5.271 | air | 14 in the patent |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.2 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.076 | mm | 0.0403 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.225 | mm | 0.0898 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.065 | mm | 0.201 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.519 | mm | 0.0922 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.333 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.888 | mm | 0.151 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.059 | mm | 0.104 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 20 deg | 3.46 | mm | 0.0692 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.36088): the printed height may be that of the image sensor,
  or a rounded field angle.
- Corrected on 2026-12-30: the stop is 1.169 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 11.38 leads there. At half to two thirds of the field the
  light spot is now 4 micrometers (rms radius); before, it was 39.
