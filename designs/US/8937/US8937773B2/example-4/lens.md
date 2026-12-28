# Wide-angle lens, 11 elements, 1 mm, f/2.43

- lens: US8937773B2/example-4
- source: US8937773B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.43
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Projection lens and projection display
apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.43, with a
half field of 62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0683 | 0.7074 | 1.491 / 57.58 | element 1, asphere |
| 2 | 3.5564 | 3.479 | air | asphere |
| 3 | 9.2249 | 0.3144 | 1.8061 / 33.27 | element 2 |
| 4 | 2.845 | 1.2196 | air |  |
| 5 | 4.1481 | 0.3146 | 1.6779 / 55.34 | element 3 |
| 6 | 2.3362 | 1.5973 | air |  |
| 7 | -4.6452 | 1.4758 | 1.62041 / 60.29 | element 4 |
| 8 | 5.33 | 0.1806 | air |  |
| 9 | 7.3824 | 1.0522 | 1.62588 / 35.7 | element 5 |
| 10 | -6.8256 | 0.0315 | air |  |
| 11 | 3.4847 | 1.5721 | 1.54072 / 47.23 | element 6 |
| 12 | -14.0652 | 1.9941 | air |  |
| 13 | -4.5157 | 0.1888 | 1.804 / 46.58 | element 7 |
| 14 | 7.3753 | 0.0316 | air | stop |
| 15 | 3.6443 | 0.9434 | 1.58313 / 59.46 | element 8, asphere |
| 16 | -3.6841 | 0.1487 | air | asphere |
| 17 | 5.4066 | 0.7281 | 1.48749 / 70.23 | element 9 |
| 18 | -2.2312 | 0.0158 | air |  |
| 19 | -5.4726 | 0.1886 | 1.90366 / 31.32 | element 10 |
| 20 | 2.8401 | 0.0314 | air |  |
| 21 | 3.0591 | 0.8872 | 1.497 / 81.54 | element 11 |
| 22 | -2.7336 | 2.9869 | air |  |
| 23 | infinity | 0.1651 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.1572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.3152503 | 1.19303E-02 | -1.9946283E-03 | -1.4350875E-05 | 4.256179E-05 | -1.565318E-06 | -2.4953421E-07 | 5.542318E-10 |
| 2 | -1.00000418198 | 1.8996373E-02 | -2.9852069E-03 | -1.69009E-04 | -4.1570218E-05 | 3.8920747E-06 | 5.2712891E-07 | 1.1725887E-07 |
| 15 | 0 | 0 | -2.038044E-02 | 0 | -2.8532257E-03 | 0 | -1.4086324E-04 | 0 |
| 16 | 0 | 0 | 1.9938452E-02 | 0 | 5.4627405E-03 | 0 | -6.0925453E-03 | 0 |

| surface | A10 |
|---|---|
| 1 | 2.5320293E-09 |
| 2 | -1.6005831E-08 |
| 15 | -2.9931843E-03 |
| 16 | 2.3244323E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.248 | mm | 0.013 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.0 deg | 1.902 | mm | 0.038 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms, stop.
- No stop is marked in the patent. Surface 14 is used because the printed reduction-side pupil
  distance (-6.435) puts the stop just (0.06 mm) in front of it; with the stop on surface 1 no
  off-axis rays pass. The image height is half the printed image circle diameter.
