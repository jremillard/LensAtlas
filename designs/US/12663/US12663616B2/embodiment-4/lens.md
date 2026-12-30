# Camera lens, 6 elements, 5.018 mm, f/1.83

- lens: US12663616B2/embodiment-4
- source: US12663616B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.018
- f_number: 1.83
- half_field_deg: 40.91
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens comprising first
to sixth lenses". It has 6 elements with spherical surfaces only. The focal length is 5.018 mm at
f/1.83, with a half field of 40.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.159 behind surface 5, as printed in the patent. The patent counts it from the front of
  the first lens: 11.615 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -11.615 | air | printed place of the stop |
| 2 | -86.511 | 1 | 1.5168 / 64.21 | 1 in the patent, element 1 |
| 3 | 4.77 | 4.844 | air | 2 in the patent |
| 4 | 13.663 | 5.93 | 1.8467 / 23.79 | 3 in the patent, element 2 |
| 5 | -16.831 | 0.03 | air | 4 in the patent |
| 6 | 5.222 | 1.828 | 1.618 / 63.41 | 5 in the patent, element 3 |
| 7 | -6.494 | 0 | air | 6 in the patent |
| 8 | -6.631 | 0.6 | 1.8467 / 23.79 | 7 in the patent, element 4 |
| 9 | 5.258 | 0.452 | air | 8 in the patent |
| 10 | -30.7 | 2.605 | 1.804 / 46.57 | 9 in the patent, element 5 |
| 11 | -6.835 | 0.1 | air | 10 in the patent |
| 12 | 7.267 | 3.303 | 1.804 / 46.57 | 11 in the patent, element 6 |
| 13 | 9.044 | 0.644 | air | 12 in the patent |
| 14 | infinity | 0.3 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 2.747 | air | 14 in the patent |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.051 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.018 | mm | 0.0201 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.69 | mm | 0.0695 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.709 | mm | 0.0777 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.966 | mm | 0.0397 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.36 | mm | 0.0269 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.386 | mm | 0.0831 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.032 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.905 deg | 3.46 | mm | 0.0692 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.159 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 11.615 leads there. At half to two thirds of the field the
  light spot is now 4 micrometers (rms radius); before, the light did not get through.
