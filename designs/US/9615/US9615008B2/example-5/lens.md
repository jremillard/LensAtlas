# Wide-angle lens, 8 elements, 3.53 mm, f/2.44

- lens: US9615008B2/example-5
- source: US9615008B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.44
- half_field_deg: 57.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements and 4 aspheric surfaces. The focal length is 3.53 mm at
f/2.44, with a half field of 57.1 degrees.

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
- Half field: 57.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.3997 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 3.3878 | 0.51 | air |  |
| 3 | 3.2477 | 0.8 | 1.8061 / 40.88 | element 2, asphere |
| 4 | 1.9742 | 1.95 | air | asphere |
| 5 | -88.8367 | 1.59 | 1.95906 / 17.47 | element 3 |
| 6 | -9.8507 | 0.1 | air |  |
| 7 | 11.9862 | 0.8 | 1.95906 / 17.47 | element 4 |
| 8 | 5.1965 | 0.26 | air |  |
| 9 | 4.1656 | 2.2 | 1.5588 / 62.55 | element 5, asphere |
| 10 | -4.0268 | 1.14 | air | asphere |
| 11 | infinity | 1.78 | air | stop |
| 12 | 23.0583 | 1.4 | 1.6968 / 55.53 | element 6 |
| 13 | -7.8003 | 0.65 | air |  |
| 14 | -3.4 | 0.85 | 1.95906 / 17.47 | element 7 |
| 15 | -7.1574 | 0.13 | air |  |
| 16 | 20.2184 | 1.2 | 1.7725 / 49.6 | element 8 |
| 17 | -20.2184 | 0.5 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.87483817 | 1.8150444E-03 | -3.817403E-04 | 9.4414249E-06 | 3.2538774E-07 |
| 4 | -1.40919307 | 1.5888165E-02 | -6.1795846E-04 | -5.9107947E-05 | 1.3181776E-05 |
| 9 | -1.41052753 | 3.0392836E-04 | -1.2207436E-04 | 1.0785639E-06 | 2.3576003E-06 |
| 10 | -0.907138935 | -7.300807E-04 | -2.8642097E-04 | 7.3438694E-05 | -6.7534421E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
