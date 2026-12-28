# Wide-angle lens, 8 elements, 3.51 mm, f/2.44

- lens: US9615008B2/example-4
- source: US9615008B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.44
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements and 2 aspheric surfaces. The focal length is 3.51 mm at
f/2.44, with a half field of 57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2922 | 1.2 | 1.788 / 47.37 | element 1 |
| 2 | 3.3941 | 1.05 | air |  |
| 3 | 3.3009 | 0.8 | 1.7703 / 47.4 | element 2, asphere |
| 4 | 2.103 | 1.93 | air | asphere |
| 5 | -29.1194 | 1.86 | 1.92286 / 18.9 | element 3 |
| 6 | -10.4715 | 0.16 | air |  |
| 7 | 5.9243 | 0.8 | 1.92286 / 18.9 | element 4 |
| 8 | 3.8686 | 0.85 | air |  |
| 9 | 6.3288 | 2.2 | 1.62041 / 60.29 | element 5 |
| 10 | -4.8444 | 1.65 | air |  |
| 11 | infinity | 0.7 | air | stop |
| 12 | -53.1201 | 1.3 | 1.691 / 54.82 | element 6 |
| 13 | -4.8861 | 0.5 | air |  |
| 14 | -3.4 | 0.8 | 1.95906 / 17.47 | element 7 |
| 15 | -6.1346 | 0.1 | air |  |
| 16 | 47.5527 | 1.2 | 1.72916 / 54.68 | element 8 |
| 17 | -18.1777 | 0.5 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.86587267 | 2.4299088E-03 | -5.8217083E-04 | 5.8152821E-06 | 6.2822673E-07 |
| 4 | -1.75612206 | 1.9345987E-02 | -1.5833305E-03 | -3.4080973E-05 | 7.5602547E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
