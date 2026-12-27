# Camera lens, 7 elements, 3.945 mm

- lens: US10838169B2/embodiment-5
- source: US10838169B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.945
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.945 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop |
| 2 | 2.582337911 | 0.703 | 1.544 / 56.09 | element 1 |
| 3 | 6.271657304 | 0.114 | air |  |
| 4 | 10.73449934 | 0.275 | 1.544 / 56.09 | element 2 |
| 5 | 10.31434797 | 0.133 | air |  |
| 6 | 4.607442758 | 0.452 | 1.544 / 56.09 | element 3 |
| 7 | -10.60731353 | 0.159 | air |  |
| 8 | -1.892183995 | 0.471 | 1.661 / 20.39 | element 4 |
| 9 | -6.3969941 | 0.119 | air |  |
| 10 | -3.212520771 | 0.441 | 1.544 / 56.09 | element 5 |
| 11 | -2.007328166 | 0.025 | air |  |
| 12 | 1.404024374 | 0.673 | 1.544 / 56.09 | element 6 |
| 13 | 1.672385919 | 0.765 | air |  |
| 14 | 7.105765275 | 0.236 | 1.661 / 20.39 | element 7 |
| 15 | 3.649355434 | 0.207 | air |  |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9446 | mm | 0.0158 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.535 | mm | 0.0603 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -627.872 | mm | 5.02 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.947 | mm | 0.0476 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.206 | mm | 0.0336 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.681 | mm | 0.0694 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.5 | mm | 0.068 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.567 | mm | 0.0925 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element4` (calculated -4.24149), `f_element7` (calculated -11.6671). The patent means something
  else, or the number was misread.
