# Wide-angle lens, 10 elements, 5.09 mm, f/2.2

- lens: US9709778B2/example-4
- source: US9709778B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 2.2
- half_field_deg: 46.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 10 elements and 2 aspheric surfaces. The focal length is
5.09 mm at f/2.2, with a half field of 46.1 degrees.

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
- Half field: 46.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4972 | 0.8 | 1.755 / 52.32 | element 1 |
| 2 | 3.6666 | 1.9227 | air |  |
| 3 | 26.2067 | 2.3002 | 1.83481 / 42.72 | element 2 |
| 4 | 4.7268 | 0.759 | air |  |
| 5 | 13.8538 | 1.8 | 1.902 / 25.1 | element 3, asphere |
| 6 | -15.699 | 0.332 | air | asphere |
| 7 | -13.6977 | 1.2632 | 1.58144 / 40.89 | element 4 |
| 8 | 6.2716 | 0.4132 | air |  |
| 9 | 8.7704 | 1.5289 | 1.59282 / 68.63 | element 5 |
| 10 | -13.9656 | 0.3 | air |  |
| 11 | infinity | 0.4002 | air | stop |
| 12 | -23.7612 | 2.7466 | 1.497 / 81.61 | element 6 |
| 13 | -5.5818 | 2 | air |  |
| 14 | -194.8426 | 3.3238 | 1.59282 / 68.63 | element 7 |
| 15 | -5.8538 | 0.8002 | 1.91082 / 35.25 | element 8 |
| 16 | -12.2478 | 0.1 | air |  |
| 17 | 20.3556 | 2.4697 | 1.497 / 81.61 | element 9 |
| 18 | -7.1828 | 0.6879 | 1.91082 / 35.25 | element 10 |
| 19 | -11.5155 | 0.544 | air |  |
| 20 | infinity | 0.8704 | 1.51633 / 64.14 |  |
| 21 | infinity | 8.6026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.42613402 | -6.2279439E-05 | 9.3755264E-05 | -1.8169543E-05 | 1.6147164E-06 |
| 6 | 4.6603977 | -2.1506448E-04 | 5.1839046E-05 | -1.8751072E-05 | 1.6078629E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.72 | mm | 0.0389 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
