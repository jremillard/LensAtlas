# Camera lens, 6 elements, 9.709 mm, f/1.83

- lens: US12663616B2/embodiment-3
- source: US12663616B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.709
- f_number: 1.83
- half_field_deg: 20.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens comprising first
to sixth lenses". It has 6 elements with spherical surfaces only. The focal length is 9.709 mm at
f/1.83, with a half field of 20.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.935 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 6.749 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -6.749 | air | printed place of the stop |
| 2 | 38.447 | 0.5 | 1.5168 / 64.21 | 1 in the patent, element 1 |
| 3 | 5.578 | 3.909 | air | 2 in the patent |
| 4 | 8.598 | 1.405 | 1.8467 / 23.79 | 3 in the patent, element 2 |
| 5 | -47.685 | 0.05 | air | 4 in the patent |
| 6 | 7.025 | 2.601 | 1.497 / 81.59 | 5 in the patent, element 3 |
| 7 | -12.31 | 0 | air | 6 in the patent |
| 8 | -12.31 | 0.721 | 2.0017 / 20.71 | 7 in the patent, element 4 |
| 9 | 6.357 | 1.926 | air | 8 in the patent |
| 10 | -21.84 | 0.95 | 1.804 / 46.57 | 9 in the patent, element 5 |
| 11 | -6.705 | 3.065 | air | 10 in the patent |
| 12 | 8.684 | 4.186 | 1.804 / 46.57 | 11 in the patent, element 6 |
| 13 | 12.195 | 1.304 | air | 12 in the patent |
| 14 | infinity | 0.3 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 3.069 | air | 14 in the patent |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.179 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.709 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.655 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.639 | mm | 0.0691 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.4 | mm | 0.0752 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.66 | mm | 0.0933 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 24.381 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.63 deg | 3.46 | mm | 0.0692 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element4` (calculated -4.10567): R7=-12.310, R8=6.357, d7=0.721, nd=2.0017
  give -4.106, the patent's Table 7 prints -4.070.
- Corrected on 2026-12-30: the stop is 0.935 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 6.749 leads there.
