# Wide-angle lens, 7 elements, 1.908 mm, f/1.85

- lens: US12436368B2/table-7
- source: US12436368B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.908
- f_number: 1.85
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.908 mm at f/1.85, with a half field
of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.849 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.229 | air |  |
| 3 | -9.832 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.7 | 0.926 | air | asphere |
| 5 | -29.217 | 1.119 | 1.842 / 22.3 | element 3, asphere |
| 6 | -6.783 | 0.844 | air | asphere |
| 7 | infinity | 0.319 | air | stop |
| 8 | -9.046 | 1.871 | 1.539 / 56 | element 4, asphere |
| 9 | -3.014 | 0.11 | air | asphere |
| 10 | 4.512 | 2.07 | 1.537 / 56.1 | element 5, asphere |
| 11 | -4.051 | 0.18 | air | asphere |
| 12 | -4.233 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 5.278 | 0.196 | air | asphere |
| 14 | 4.889 | 2.238 | 1.539 / 56 | element 7, asphere |
| 15 | -5.312 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.705E-02 | -2.312E-03 | 1.491E-04 | -3.304E-06 |
| 4 | 0 | 2.674E-02 | 1.746E-04 | 9.932E-04 | -3.207E-04 |
| 5 | 0 | 4.283E-03 | 2.746E-03 | -5.856E-04 | -8.119E-05 |
| 6 | 0 | 1.137E-02 | 1.758E-03 | -8.455E-04 | 5.616E-05 |
| 8 | 0 | 1.466E-02 | -3.524E-03 | 1.693E-04 | -1.27E-04 |
| 9 | 0 | 1.783E-04 | 4.792E-04 | -2.134E-04 | 0 |
| 10 | 0 | -6.647E-03 | 8.865E-04 | -7.772E-05 | 1.018E-05 |
| 11 | 0 | -1.542E-02 | 9.416E-03 | -1.845E-03 | 1.155E-04 |
| 12 | 0 | -9.448E-03 | 6.847E-03 | -1.62E-03 | 7.629E-05 |
| 13 | 0 | 3.678E-03 | -1.342E-03 | 5.264E-05 | -5.933E-07 |
| 14 | -0.566 | -2.428E-03 | 4.665E-04 | -6.586E-05 | 1.414E-06 |
| 15 | -12.5 | -7.634E-03 | 1.633E-03 | -1.443E-04 | 3.388E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.908 | mm | 0.00763 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.681 | mm | 0.0534 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.886 | mm | 0.0391 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.258 | mm | 0.0821 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.564 | mm | 0.0605 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.342 | mm | 0.0347 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.402 | mm | 0.0272 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.116 | mm | 0.0409 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.501 | mm | 0.01 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 3 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
