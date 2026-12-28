# Wide-angle lens, 7 elements, 0.97 mm, f/2

- lens: US10698180B2/embodiment-3
- source: US10698180B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 2
- half_field_deg: 96.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 8 aspheric surfaces. The focal
length is 0.97 mm at f/2, with a half field of 96.5 degrees.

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
- Half field: 96.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.51 | 1 | 1.904 / 31.4 | element 1 |
| 2 | 3.097 | 1.918 | air |  |
| 3 | -19.007 | 0.884 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.696 | 1.466 | air | asphere |
| 5 | -24.088 | 1.67 | 1.582 / 30.2 | element 3, asphere |
| 6 | -4.533 | 1.203 | air | asphere |
| 7 | infinity | 0.025 | air | stop |
| 8 | 6.295 | 3.22 | 1.804 / 46.6 | element 4 |
| 9 | -5.319 | 0.041 | air |  |
| 10 | infinity | 0.107 | air |  |
| 11 | 4.203 | 1.006 | 1.639 / 23.5 | element 5, asphere |
| 12 | 0.616 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 13 | 0.59 | 3.166 | 1.544 / 55.9 | element 7, asphere |
| 14 | -2.182 | 0.2 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 17.963 | 4.2822E-02 | -8.8591E-03 | 7.2321E-04 | -2.1635E-05 |
| 4 | -0.80294 | 1.0692E-01 | 1.5522E-02 | -1.0629E-02 | -6.6888E-04 |
| 5 | -85.701 | 1.4301E-02 | -9.2035E-03 | 5.0616E-03 | -2.0591E-03 |
| 6 | 5.6899 | 3.3529E-03 | 1.6321E-03 | -2.5661E-03 | 9.2501E-04 |
| 11 | -10.441 | -1.9402E-02 | 7.5481E-03 | -4.4567E-03 | 1.0117E-03 |
| 12 | -1.2074 | -2.1637E-02 | -4.3409E-02 | 4.162E-02 | -1.0811E-02 |
| 13 | -1.051 | -9.9109E-02 | -1.0289E-01 | 1.0235E-01 | -2.4403E-02 |
| 14 | -1.5327 | -1.554E-03 | 1.369E-02 | -7.1278E-03 | 1.2619E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.97 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.82 | mm | 0.0226 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.3 | mm | 0.0744 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.27 | mm | 0.0102 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.43 | mm | 0.0114 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
