# Wide-angle lens, 6 elements, 2.415 mm, f/2.4

- lens: US11314043B2/embodiment-1
- source: US11314043B2
- example: Embodiment 1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.415
- f_number: 2.4
- half_field_deg: 52.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly including
six lenses of −−++−+ refractive powers". It has 6 elements with spherical surfaces only. The focal
length is 2.415 mm at f/2.4, with a half field of 52.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.87 | 0.74 | 1.7 / 56.4 | element 1 |
| 2 | 3.36 | 2.98 | air |  |
| 3 | -15.42 | 0.73 | 1.52 / 64.2 | element 2 |
| 4 | 4.61 | 1.32 | air |  |
| 5 | 7.96 | 1.46 | 1.85 / 32.2 | element 3 |
| 6 | -21.91 | 3.48 | air |  |
| 7 | infinity | 1.06 | air | stop |
| 8 | 19.23 | 1.78 | 1.7 / 55.4 | element 4 |
| 9 | -3 | 0.6 | 1.92 / 20.9 | element 5 |
| 10 | -7.01 | 0.11 | air |  |
| 11 | 9.95 | 1.08 | 1.84 / 43.1 | element 6 |
| 12 | -45.25 | 0 | air |  |
| 13 | infinity | 0.4 | 1.52 / 64.2 |  |
| 14 | infinity | 4.94 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.2 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4147 | mm | 0.00966 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.76 | mm | 0.0541 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.99 | mm | 0.0559 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.81 | mm | 0.0785 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The sentence before Table 3 gives the focal length as 2.4517 mm, but the table itself gives 2.4147
  mm, which is used.
- **Doubtful value** `f_element5` (calculated -6.14068): table values agree with the text, but
  S29-S210 give -6.14 against the printed -6.07, more than rounding of the data explains.
