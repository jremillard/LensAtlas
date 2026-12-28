# Telephoto lens, 8 elements, 12.9 mm, f/3.69

- lens: US12092801B2/embodiment-5
- source: US12092801B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 3.69
- half_field_deg: 5.82
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, imaging
module and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length is 12.9
mm at f/3.69, with a half field of 5.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.4531 | 1.2089 | 1.618 / 63.39 | element 1 |
| 2 | -13.5726 | 0.03 | air |  |
| 3 | -27.1643 | 0.354 | 1.755 / 27.58 | element 2 |
| 4 | 14.5843 | 0.8097 | air |  |
| 5 | 8.6164 | 0.6 | 1.544 / 56.11 | element 3, asphere |
| 6 | 7.8151 | 0.8717 | air | asphere |
| 7 | 11.2496 | 0.7277 | 1.671 / 19.24 | element 4, asphere |
| 8 | 15.9112 | 17.245 | air | asphere |
| 9 | 9.3778 | 0.8745 | 1.618 / 63.39 | element 5 |
| 10 | 1464.2189 | 0.03 | air |  |
| 11 | 6.4609 | 1 | 1.658 / 50.88 | element 6 |
| 12 | 21.158 | 0.3205 | air |  |
| 13 | 53.0806 | 1.9 | 1.717 / 29.62 | element 7 |
| 14 | 4.5389 | 0.4938 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 14.0449 | 1.0421 | 1.544 / 56.11 | element 8, asphere |
| 17 | -82.9117 | 11.03 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.17 |  |
| 19 | infinity | 1.8523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -2.55E-03 | 0 |
| 6 | 0 | -2.89E-03 | 2E-05 |
| 7 | 0 | -2.7E-04 | 3E-05 |
| 8 | 0 | -1.3E-04 | 2E-05 |
| 16 | 0 | -2.4E-04 | 0 |
| 17 | 0 | -1.9E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.0516 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.649145 | mm | 0.205 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.43838 | mm | 0.0995 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -209.2662 | mm | 1.67 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 53.310456 | mm | 0.426 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.224767 | mm | 0.122 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.70469 | mm | 0.11 | printed | TABLE-US-00016 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.991823 | mm | 0.0559 | printed | TABLE-US-00016 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 22.083709 | mm | 0.177 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 26.734): R1 -73.4531, R2 -13.5726, n 1.618 give 26.73,
  not the printed 25.649.
- **Doubtful value** `f_element4` (calculated 53.849): printed element focal length is about 1%
  below what the table's radii and index 1.671 give.
