# Wide-angle lens, 6 elements, 2.08 mm, f/2.05

- lens: US10175454B2/embodiment-3
- source: US10175454B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 2.05
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 2.08 mm at f/2.05, with a half field of 95 degrees.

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
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.284 | 2.45 | 1.804 / 46.6 | element 1 |
| 2 | 4.463 | 4.873 | air |  |
| 3 | -5.906 | 2.976 | 1.614 / 26 | element 2, asphere |
| 4 | -4.196 | 1.187 | air | asphere |
| 5 | 10.282 | 2.519 | 1.544 / 56 | element 3, asphere |
| 6 | -2.81 | -0.098 | air | asphere |
| 7 | infinity | 0.296 | air | stop |
| 8 | 18.607 | 0.45 | 1.661 / 20.3 | element 4, asphere |
| 9 | 2.214 | 0.157 | air | asphere |
| 10 | 3.777 | 1.481 | 1.544 / 56 | element 5, asphere |
| 11 | -2.746 | 1.159 | air | asphere |
| 12 | 33.588 | 0.6 | 1.642 / 22.5 | element 6, asphere |
| 13 | 2.653 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.8709 | -4.0867E-04 | -1.1601E-04 | 5.319E-06 | -1.6547E-08 | -1.2795E-09 | 0 | 0 |
| 4 | -6.5747 | -1.5888E-03 | -1.8703E-05 | 6.2157E-06 | -3.109E-07 | 6.6786E-09 | 0 | 0 |
| 5 | -20.868 | 8.4982E-03 | -3.4039E-03 | 5.6649E-04 | -6.6654E-05 | 0 | 0 | 0 |
| 6 | -20.448 | -3.4281E-02 | 2.5412E-02 | -1.9514E-02 | 8.4644E-03 | -1.6439E-03 | 0 | 0 |
| 8 | 73.377 | -1.5568E-03 | -2.5511E-02 | 1.4269E-02 | -6.9753E-03 | 1.2864E-03 | 7.7638E-05 | 0 |
| 9 | -2.7815 | -7.3535E-02 | 6.978E-02 | -4.9217E-02 | 2.1134E-02 | -5.5859E-03 | 6.476E-04 | 0 |
| 10 | 1.516 | -5.0187E-02 | 4.4649E-02 | -2.7201E-02 | 1.4724E-02 | -5.9481E-03 | 1.3935E-03 | -1.3724E-04 |
| 11 | -6.6551 | -5.0873E-02 | 1.9916E-02 | -1.1409E-02 | 8.8402E-03 | -4.5391E-03 | 1.3704E-03 | -1.6007E-04 |
| 12 | 99 | -1.38E-01 | 4.483E-02 | -1.925E-02 | 8.4934E-03 | -2.5098E-03 | 4.1074E-04 | -2.7093E-05 |
| 13 | -11.468 | -6.3132E-02 | 1.9403E-02 | -5.2909E-03 | 1.0358E-03 | -1.3195E-04 | 9.5945E-06 | -2.8593E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.29 | mm | 0.0583 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.21 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 6, 8 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
