# Telephoto lens, 5 elements, 17.9 mm, f/2

- lens: US7787196B2/example-10
- source: US7787196B2
- example: Example 10, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.9
- f_number: 2
- half_field_deg: 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has
5 elements with spherical surfaces only. The focal length is 17.9 mm at f/2, with a half field of
11.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 7.05 | 4.51 | 1.5168 / 64.2 | element 1 |
| 3 | -53.85 | 0.81 | air |  |
| 4 | -13.25 | 4.09 | 1.9229 / 18.9 | element 2 |
| 5 | -27.13 | 0.5 | air |  |
| 6 | 17.37 | 3 | 1.713 / 53.9 | element 3 |
| 7 | -57 | 2.54 | air |  |
| 8 | -5.06 | 0.91 | 1.9229 / 18.9 | element 4 |
| 9 | -10.1 | 1.74 | 1.883 / 40.8 | element 5 |
| 10 | -10.05 | 2.37 | air |  |
| 11 | infinity | 0.9 | 1.5231 / 54.5 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.9 | mm | 0.0716 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.4 | mm | 0.0992 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.7 | mm | 0.262 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19 | mm | 0.152 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.7 | mm | 0.118 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element4` (calculated -12.0297). The patent means something else, or the number was misread.
