# Wide-angle lens, 5 elements, 1.2 mm, f/2.02

- lens: US9348115B1/embodiment-4
- source: US9348115B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2.02
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 8 aspheric surfaces. The focal
length is 1.2 mm at f/2.02, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.169 | 0.8 | 1.724 / 38.1 | element 1 |
| 2 | 2.414 | 2.449 | air |  |
| 3 | -4.754 | 3.292 | 1.639 / 23.5 | element 2, asphere |
| 4 | -2.356 | 0.833 | air | asphere |
| 5 | infinity | 0.056 | air | stop |
| 6 | 5.866 | 0.96 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.242 | 0.112 | air | asphere |
| 8 | -0.618 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.407 | 0.05 | air | asphere |
| 10 | 1.3 | 0.685 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.297 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.39453 | 3.8865E-03 | -2E-03 | 3.0913E-04 | -1.5003E-05 |
| 4 | -6.3682 | -1.5376E-02 | 4.2303E-03 | -6.9971E-04 | 5.4637E-05 |
| 6 | -99 | 1.4428E-01 | -4.5306E-01 | 9.9742E-01 | -1.3072E+00 |
| 7 | -1.8708 | -3.0455E-01 | 3.1152E-01 | -3.058E-01 | 4.5835E-02 |
| 8 | -3.5947 | -4.0794E-01 | 8.3902E-01 | -8.7187E-01 | 4.2659E-01 |
| 9 | -99 | 2.0053E-03 | 9.2919E-02 | -3.5895E-02 | 2.3411E-02 |
| 10 | -4.8487 | -5.1443E-03 | 4.3992E-02 | -3.999E-02 | 7.6013E-03 |
| 11 | 26.476 | 1.7479E-01 | -7.2649E-02 | 2.6162E-03 | 1.0901E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
