# Wide-angle lens, 8 elements, 3.9 mm, f/1.5

- lens: US12481131B2/embodiment-2
- source: US12481131B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.5
- half_field_deg: 52.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 2 aspheric surfaces. The focal length
is 3.9 mm at f/1.5, with a half field of 52.9 degrees.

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
- Half field: 52.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6 | 1 | 1.729 / 54.7 | element 1 |
| 2 | 4.31 | 3.297 | air |  |
| 3 | 34.07 | 1.26 | 1.946 / 17.9 | element 2 |
| 4 | -51.86 | 1.114 | air |  |
| 5 | -6.49 | 4 | 1.802 / 44.3 | element 3 |
| 6 | -8.95 | -0.133 | air |  |
| 7 | infinity | 0.233 | air | stop |
| 8 | 9.2 | 2.273 | 1.729 / 54.7 | element 4 |
| 9 | -7.46 | 0.005 | 1.514 / 38.8 |  |
| 10 | -7.46 | 0.6 | 1.808 / 22.8 | element 5 |
| 11 | -168.88 | 2.244 | air |  |
| 12 | 6.59 | 2.696 | 1.788 / 47.5 | element 6 |
| 13 | -51.03 | 0.657 | air |  |
| 14 | infinity | 0.09 | air |  |
| 15 | -22.37 | 0.6 | 1.893 / 20.4 | element 7, asphere |
| 16 | -29.33 | 0.571 | air | asphere |
| 17 | -27.47 | 0.7 | 1.946 / 17.9 | element 8 |
| 18 | 34.01 | 1 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 1.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -39.4556 | 9.7647943E-04 | 4.6862034E-04 | -6.7972016E-05 | 3.3114915E-06 | -6.5794459E-08 |
| 16 | -43.2444 | 3.8950194E-03 | 5.0999656E-04 | -5.3619313E-05 | 2.2754707E-06 | -6.1240152E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.94 | mm | 0.0635 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.89 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -106.36 | mm | 0.851 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.56 | mm | 0.0605 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -109.98 | mm | 0.88 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -15.98 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.68 | mm | 0.0774 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
