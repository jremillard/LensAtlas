# Wide-angle lens, 10 elements, 6.48 mm, f/1.64

- lens: US12210139B2/embodiment-6
- source: US12210139B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.48
- f_number: 1.64
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.48 mm at
f/1.64, with a half field of 48.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.0026 | 0.7 | 1.693 / 53.2 | element 1, asphere |
| 2 | 5.7194 | 2.011 | air | asphere |
| 3 | 42.065 | 2.227 | 1.923 / 20.9 | element 2 |
| 4 | -23.8861 | -0.082 | air |  |
| 5 | infinity | 0.483 | air | stop |
| 6 | -8.395 | 3.128 | 1.847 / 23.8 | element 3 |
| 7 | -175.4386 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | -175.4386 | 2.365 | 1.729 / 54.7 | element 5 |
| 9 | -8.6236 | 0.491 | air |  |
| 10 | infinity | -0.441 | air |  |
| 11 | 14.6621 | 4.203 | 1.806 / 40.7 | element 6, asphere |
| 12 | -11.1977 | 0.05 | air | asphere |
| 13 | -188.6792 | 3.231 | 1.729 / 54.7 | element 7 |
| 14 | -8.0719 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -8.0719 | 0.7 | 1.805 / 25.5 | element 9 |
| 16 | 9.4058 | 1.491 | air |  |
| 17 | 12.3839 | 4.985 | 1.729 / 54.7 | element 10 |
| 18 | -196.0784 | 1.5 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 2.049 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -95 | 1.9065E-03 | -1.5739E-04 | 8.38189E-06 | -2.32138E-07 | 2.52835E-09 |
| 2 | -1.53989 | 3.77588E-03 | -2.97686E-05 | -7.16523E-06 | 1.26619E-06 | -1.77876E-08 |
| 11 | 2.3241 | -1.91023E-04 | 3.1202E-06 | -1.35758E-07 | 4.41087E-09 | -1.93072E-11 |
| 12 | 0.0501794 | 2.26127E-04 | 2.39755E-06 | 2.25216E-08 | -1.74476E-09 | 9.2703E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.48 | mm | 0.0259 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.78 | mm | 0.134 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.5 | mm | 0.084 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.36 | mm | 0.0989 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.49 | mm | 0.0679 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.48 | mm | 0.0918 | printed | TABLE-US-00015 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 16.14 | mm | 0.129 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
