# Wide-angle lens, 8 elements, 4.26 mm, f/1.65

- lens: US12481131B2/embodiment-5
- source: US12481131B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 1.65
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 2 aspheric surfaces. The focal length
is 4.26 mm at f/1.65, with a half field of 50.2 degrees.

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
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.66 | 1 | 1.772 / 49.6 | element 1 |
| 2 | 4.38 | 2.32 | air |  |
| 3 | 16.23 | 1.36 | 1.923 / 18.9 | element 2 |
| 4 | infinity | 2.02 | air |  |
| 5 | -5.22 | 2.6 | 1.729 / 54.7 | element 3 |
| 6 | -6.4 | -0.43 | air |  |
| 7 | infinity | 0.53 | air | stop |
| 8 | 10.63 | 3.28 | 1.717 / 47.9 | element 4 |
| 9 | -4.4 | 0.005 | 1.514 / 38.8 |  |
| 10 | -4.4 | 0.6 | 1.762 / 26.5 | element 5 |
| 11 | -312.5 | 0.1 | air |  |
| 12 | 7.32 | 2.49 | 1.618 / 63.3 | element 6 |
| 13 | -30.98 | 1.04 | air |  |
| 14 | infinity | -0.07 | air |  |
| 15 | 34.9 | 2.17 | 1.693 / 53.2 | element 7, asphere |
| 16 | -10.87 | 0.74 | air | asphere |
| 17 | -5.92 | 0.6 | 1.834 / 37.2 | element 8 |
| 18 | -43.05 | 1 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 1.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 90 | -1.0196457E-03 | 5.5871266E-05 | -4.9770573E-06 | 6.0764476E-07 | -3.0002586E-08 |
| 16 | -7.27315 | 2.2668913E-04 | 3.564024E-06 | 1.0049049E-05 | -2.6740656E-07 | 4.4728845E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.59 | mm | 0.141 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -583.09 | mm | 4.66 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.78 | mm | 0.0382 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.82 | mm | 0.0786 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.19 | mm | 0.0975 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
- **Doubtful value** `f_element3` (calculated -547.129): very weak element; the rounded printed data
  give -547 against the printed -583.09.
