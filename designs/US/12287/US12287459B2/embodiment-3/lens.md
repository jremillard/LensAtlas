# Camera lens, 7 elements, 3.155 mm

- lens: US12287459B2/embodiment-3
- source: US12287459B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.155
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.155 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.524008484 | 1.013 | 1.755 / 52.32 | element 1 |
| 2 | 2.571020153 | 2.362 | air |  |
| 3 | 8.978686838 | 1 | 1.946 / 17.94 | element 2 |
| 4 | 6.145629393 | 0.219 | air |  |
| 5 | infinity | 0.104 | air | stop |
| 6 | -19.61687006 | 4.964 | 1.593 / 68.34 | element 3 |
| 7 | -5.319766826 | 0.12 | air |  |
| 8 | 16.21585425 | 3.876 | 1.835 / 42.73 | element 4 |
| 9 | -14.60378116 | 1.594 | air |  |
| 10 | 11.36053902 | 1 | 1.946 / 17.94 | element 5 |
| 11 | 4.371465224 | 0.001 | air |  |
| 12 | 4.371465224 | 2.846 | 1.593 / 68.34 | element 6 |
| 13 | 50 | 0.05 | air |  |
| 14 | 9.627529247 | 1.61 | 1.835 / 42.73 | element 7 |
| 15 | 36.33531784 | 0.242 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.17 |  |
| 17 | infinity | 2.453 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1546 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.244 | mm | 0.042 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.636 | mm | 0.197 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.873 | mm | 0.087 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.723 | mm | 0.0778 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.997 | mm | 0.064 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.876 | mm | 0.063 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 15.206 | mm | 0.122 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -24.8535), `f_element5` (calculated -8.07281). The patent means something else, or the number was
  misread.
