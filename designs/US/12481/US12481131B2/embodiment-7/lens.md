# Wide-angle lens, 8 elements, 4.18 mm, f/1.46

- lens: US12481131B2/embodiment-7
- source: US12481131B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 1.46
- half_field_deg: 51.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 4 aspheric surfaces. The focal length
is 4.18 mm at f/1.46, with a half field of 51.7 degrees.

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
- Half field: 51.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.59 | 1.25 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.38 | 3.032 | air | asphere |
| 3 | 10.45 | 1.865 | 1.74 / 28.3 | element 2 |
| 4 | -71.51 | 2.537 | air |  |
| 5 | -5.76 | 1.762 | 1.959 / 17.5 | element 3 |
| 6 | -7.33 | -0.435 | air |  |
| 7 | infinity | 0.808 | air | stop |
| 8 | 9.44 | 3.254 | 1.697 / 56.2 | element 4 |
| 9 | -4.96 | 0.005 | 1.55 / 43.9 |  |
| 10 | -4.96 | 0.6 | 1.717 / 29.5 | element 5 |
| 11 | 17.76 | 0.1 | air |  |
| 12 | 6.73 | 2.729 | 1.804 / 46.6 | element 6 |
| 13 | -66.96 | 1.058 | air |  |
| 14 | 14.87 | 1.295 | 1.923 / 20.9 | element 7, asphere |
| 15 | -20.03 | 0.05 | air | asphere |
| 16 | -51.4 | 0.7 | 1.959 / 17.5 | element 8 |
| 17 | 9 | 1 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 1.895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6579893E-05 | 4.8079623E-06 | -2.2987559E-07 | 5.2893637E-09 | -4.4306421E-11 | -4.7035593E-14 | 3.5754942E-17 |
| 2 | -0.335083 | -1.2340104E-04 | -4.2933174E-05 | 5.4856457E-06 | -5.0683818E-07 | 2.0231971E-08 | -3.3725928E-10 | 0 |
| 14 | -42.0659 | -6.6919615E-04 | -1.3629537E-04 | -1.0333931E-05 | 2.6182418E-06 | -9.6254149E-08 | 0 | 0 |
| 15 | 26.8896 | 6.5145916E-04 | -8.1504644E-05 | 1.112628E-05 | 3.0293996E-07 | 1.452533E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.8 | mm | 0.0544 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.44 | mm | 0.0995 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -61.58 | mm | 0.493 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.14 | mm | 0.0411 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.74 | mm | 0.0619 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.42 | mm | 0.0754 | printed | TABLE-US-00018 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -7.94 | mm | 0.0635 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
- **Doubtful value** `f_element3` (calculated -62.2328): the rounded radii of this weak meniscus
  give -62.23 against the printed -61.58.
