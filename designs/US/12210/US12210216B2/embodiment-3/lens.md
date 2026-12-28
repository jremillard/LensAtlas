# Wide-angle lens, 7 elements, 2.428 mm, f/1.64

- lens: US12210216B2/embodiment-3
- source: US12210216B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.428
- f_number: 1.64
- half_field_deg: 76.39
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 2.428 mm at
f/1.64, with a half field of 76.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.3905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.02891786 | 1.537 | 1.834 / 37.21 | element 1 |
| 2 | 3.405466722 | 2.574 | air |  |
| 3 | 10.05507463 | 0.7 | 1.589 / 61.25 | element 2 |
| 4 | 3.273668219 | 1.817 | air |  |
| 5 | 7.874553071 | 2.553 | 1.946 / 17.94 | element 3 |
| 6 | 6.011209858 | 0.35 | air |  |
| 7 | infinity | 0.297 | air | stop |
| 8 | 18.51272287 | 3.532 | 1.835 / 42.73 | element 4 |
| 9 | -6.778274784 | 1.014 | air |  |
| 10 | 13.50183513 | 2.694 | 1.593 / 68.34 | element 5 |
| 11 | -8.695084221 | 0.089 | air |  |
| 12 | 10.01989308 | 2.296 | 1.593 / 68.34 | element 6 |
| 13 | -5.526081598 | 0.001 | air |  |
| 14 | -5.526081598 | 0.7 | 1.946 / 17.94 | element 7 |
| 15 | -29.49173625 | 0.468 | air |  |
| 16 | infinity | 0.55 | 1.516 / 64.16 |  |
| 17 | infinity | 2.828 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4275 | mm | 0.00971 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.453 | mm | 0.0596 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.542 | mm | 0.0683 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -80.446 | mm | 0.644 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.321 | mm | 0.0506 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.32 | mm | 0.0746 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.341 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.221 | mm | 0.0578 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.3905 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element7` (calculated -7.29202): element focal lengths are computed at the
  555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (calculated 3.27673): the printed height may be that of the image sensor,
  or a rounded field angle.
