# Wide-angle lens, 7 elements, 4.258 mm, f/1.2

- lens: US9857565B2/embodiment-3
- source: US9857565B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.258
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.258 mm at f/1.2,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0012 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.38081421 | 2.135 | 1.517 / 64.2 | element 1 |
| 2 | 10.35294606 | 6.457 | air |  |
| 3 | -92.78798953 | 1.854 | 1.517 / 64.2 | element 2 |
| 4 | 9.699387292 | 3.3 | air |  |
| 5 | 603.718031 | 15.871 | 1.923 / 20.88 | element 3 |
| 6 | -38.67093408 | 5.605 | air |  |
| 7 | infinity | 0.213 | air | stop |
| 8 | 12.95142318 | 8.596 | 1.497 / 81.61 | element 4 |
| 9 | -10.59258829 | 0.176 | air |  |
| 10 | -10.2758272 | 0.817 | 2.003 / 19.32 | element 5 |
| 11 | -21.74993939 | 0.361 | air |  |
| 12 | 11.39458955 | 5.366 | 1.639 / 44.87 | element 6 |
| 13 | -77.02360185 | 2.89 | air |  |
| 14 | 10.17998513 | 2.352 | 1.65 / 21.4 | element 7, asphere |
| 15 | 8.62028362 | 1.3 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -9.090123 | 2.818727E-04 | -4.13083E-05 | -1.401488E-07 | 1.142748E-08 |
| 15 | -7.836512 | 1.291554E-03 | -7.390155E-05 | 1.130612E-06 | 2.350505E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2575 | mm | 0.017 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.125 | mm | 0.185 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.84 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.517247 | mm | 0.316 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.314 | mm | 0.107 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.963 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.84 | mm | 0.127 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -213.052192 | mm | 1.7 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 39.8474), `f_element5` (calculated -20.1383): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
