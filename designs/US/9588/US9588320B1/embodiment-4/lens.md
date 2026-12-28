# Wide-angle lens, 6 elements, 3.458 mm, f/1.6

- lens: US9588320B1/embodiment-4
- source: US9588320B1
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.458
- f_number: 1.6
- half_field_deg: 70.01
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 3.458 mm at f/1.6,
with a half field of 70.01 degrees.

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
- Half field: 70.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.82143808 | 0.854 | 1.497 / 81.61 | element 1 |
| 2 | 4.526040094 | 1.933 | air |  |
| 3 | 6.048242554 | 0.696 | 1.565 / 58 | element 2, asphere |
| 4 | 2.604224743 | 3.998 | air | asphere |
| 5 | 24.02357352 | 3.274 | 2.003 / 19.32 | element 3 |
| 6 | 15.89590754 | 0.684 | air |  |
| 7 | infinity | -0.454 | air | stop |
| 8 | 9.770584895 | 1.611 | 1.565 / 58 | element 4, asphere |
| 9 | -6.260698691 | 0.833 | air | asphere |
| 10 | 7.867856365 | 5.055 | 1.565 / 58 | element 5, asphere |
| 11 | -4.826558934 | 0.076 | air | asphere |
| 12 | -4.233384205 | 0.965 | 1.65 / 21.4 | element 6, asphere |
| 13 | -10.84267962 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 4.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.895753 | -6.872493E-04 | -5.713381E-05 | -4.922138E-07 | 4.37928E-08 |
| 4 | -0.5305419 | -5.196963E-04 | -9.126514E-05 | 7.401893E-06 | -1.324272E-06 |
| 8 | 1.287252 | 4.118629E-04 | -1.136292E-05 | -2.276806E-06 | 9.598033E-08 |
| 9 | -0.07238133 | 8.346616E-05 | 3.769059E-06 | -9.982125E-07 | 7.40288E-08 |
| 10 | -1.102549 | -3.694356E-04 | -6.297694E-05 | 2.259523E-06 | -4.631574E-07 |
| 11 | -0.03507269 | -3.892551E-04 | 4.799095E-05 | 8.167494E-06 | -3.644669E-07 |
| 12 | 0.08157804 | 2.276216E-03 | 1.211605E-04 | -4.236754E-07 | 3.715526E-07 |
| 13 | -16.79229 | 1.527674E-03 | 6.710888E-05 | -4.237391E-06 | 4.259586E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.458 | mm | 0.0138 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.166 | mm | 0.0893 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.705 | mm | 0.0696 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -58.223 | mm | 0.466 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.986 | mm | 0.0559 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.166 | mm | 0.0493 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.246 | mm | 0.09 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.01 deg | 4 | mm | 0.08 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element6` (calculated -11.3366): element focal length computed at the 555 nm
  reference wavelength while the listed index/Abbe are d-line values; high-dispersion element
  differs by 1-2%.
