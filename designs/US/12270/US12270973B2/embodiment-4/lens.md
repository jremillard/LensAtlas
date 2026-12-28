# Wide-angle lens, 7 elements, 3.369 mm, f/1.64

- lens: US12270973B2/embodiment-4
- source: US12270973B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.369
- f_number: 1.64
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system including seven lenses of −+−++−+, −+++−++ or −−++−++ refractive powers". It has 7
elements with spherical surfaces only. The focal length is 3.369 mm at f/1.64, with a half field of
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
| 1 | 14.13726392 | 1 | 1.755 / 52.32 | element 1 |
| 2 | 2.778329129 | 1.769 | air |  |
| 3 | 10.83042628 | 2.73 | 1.946 / 17.94 | element 2 |
| 4 | 9.333586527 | 0.185 | air |  |
| 5 | infinity | 0.13 | air | stop |
| 6 | -81.24010171 | 5 | 1.593 / 68.34 | element 3 |
| 7 | -5.553178922 | 0.06 | air |  |
| 8 | 14.38931727 | 2.077 | 1.835 / 42.73 | element 4 |
| 9 | -22.0791214 | 1.049 | air |  |
| 10 | 11.24981742 | 1.144 | 1.946 / 17.94 | element 5 |
| 11 | 4.786488409 | 0.001 | air |  |
| 12 | 4.786488409 | 2.624 | 1.593 / 68.34 | element 6 |
| 13 | 50 | 0.05 | air |  |
| 14 | 11.24043879 | 2.033 | 1.835 / 42.73 | element 7 |
| 15 | 20.92902617 | 0.348 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.17 |  |
| 17 | infinity | 2.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3687 | mm | 0.0135 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.744 | mm | 0.038 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -648.381 | mm | 5.19 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.787 | mm | 0.0783 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.669 | mm | 0.0854 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.546 | mm | 0.0764 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.717 | mm | 0.0697 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 26.433 | mm | 0.211 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 56 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00014 or the text next to it |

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
- **Doubtful values** `f_element2` (calculated -629.617), `f_element5` (calculated -9.63584):
  computed at the 555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
