# Zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6

- lens: US8023199B2/example-3
- source: US8023199B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 21.56
- f_number: 3.5 to 6
- half_field_deg: 45.78 to 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.49 to 21.56 mm at f/3.5
to 6, with a half field of 45.78 to 9.75 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.49 | 3.5 | 45.785 | 18.9 | 2.56 | 3.49 |
| 2 | 9.8 | 5.03 | 21.175 | 6.72 | 8.06 | 3.63 |
| 3 | 21.56 | 6 | 9.75 | 1.5 | 20.97 | 2.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.838 | 1.8 | air | asphere |
| 3 | 10.926 | 2 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 28.379 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.32 | 1.53 | 1.70656 / 52.36 | element 3, asphere |
| 7 | -30.201 | 0.1 | air | asphere |
| 8 | 10.8 | 1.75 | 1.7725 / 49.6 | element 4 |
| 9 | -13.682 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 3.889 | 0.6 | air |  |
| 11 | 9.527 | 1.1 | 1.497 / 81.54 | element 6 |
| 12 | 57.115 | d12 | air |  |
| 13 | 73.671 | 1.4 | 1.85135 / 40.1 | element 7 |
| 14 | -23.751 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.01305E-04 | -5.00245E-06 | 2.08702E-08 | 0 |
| 2 | -3.135 | 6.81679E-04 | 1.92654E-05 | -4.90041E-07 | 2.88794E-09 |
| 3 | 0 | -5.84207E-04 | 2.05468E-05 | -2.38179E-07 | 0 |
| 4 | 0 | -3.27069E-04 | 1.33908E-05 | -2.09187E-07 | 0 |
| 6 | -0.16 | -5.55522E-04 | 3.64091E-05 | -8.5294E-06 | 7.546E-07 |
| 7 | 0 | 1.67778E-04 | 3.09282E-05 | -6.8059E-06 | 7.52751E-07 |
| 14 | 0 | 3.64817E-04 | -1.11486E-05 | 1.98493E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.785 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.92 | mm | 0.0197 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.87 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
