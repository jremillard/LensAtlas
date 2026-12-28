# Wide-angle lens, 7 elements, 3.267 mm, f/1.64

- lens: US12270973B2/embodiment-6
- source: US12270973B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.267
- f_number: 1.64
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system including seven lenses of −+−++−+, −+++−++ or −−++−++ refractive powers". It has 7
elements with spherical surfaces only. The focal length is 3.267 mm at f/1.64, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.381908264 | 1 | 1.755 / 52.32 | element 1 |
| 2 | 2.662464749 | 1.865 | air |  |
| 3 | 14.49338316 | 2.73 | 1.946 / 17.94 | element 2 |
| 4 | 10.42373821 | 0.16 | air |  |
| 5 | infinity | 0.12 | air | stop |
| 6 | -17.19380106 | 5 | 1.593 / 68.34 | element 3 |
| 7 | -5.192790123 | 0.06 | air |  |
| 8 | 11.30761047 | 1.875 | 1.835 / 42.73 | element 4 |
| 9 | -50.8865342 | 1.744 | air |  |
| 10 | 10.93106985 | 1 | 1.946 / 17.94 | element 5 |
| 11 | 4.599181732 | 0.001 | air |  |
| 12 | 4.599181732 | 2.713 | 1.593 / 68.34 | element 6 |
| 13 | 50 | 0.05 | air |  |
| 14 | 10.35581591 | 2.014 | 1.835 / 42.73 | element 7 |
| 15 | 37.55066215 | 0.232 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.17 |  |
| 17 | infinity | 2.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2667 | mm | 0.0131 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.243 | mm | 0.0419 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -57.798 | mm | 0.462 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.834 | mm | 0.0867 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.189 | mm | 0.0895 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.006 | mm | 0.072 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.336 | mm | 0.0667 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.499 | mm | 0.132 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 56 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -9.09098): computed at the 555 nm reference
  wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
