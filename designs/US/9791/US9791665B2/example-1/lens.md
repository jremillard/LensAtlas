# Camera lens, 9 elements, 16.439 mm, f/1.85

- lens: US9791665B2/example-1
- source: US9791665B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.439
- f_number: 1.85
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 16.439 mm at f/1.85, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.39198 | 1.4 | 1.58913 / 61.13 | element 1 |
| 2 | 15.90897 | 6 | air |  |
| 3 | 23.52931 | 1.5 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 11.9 | 19.063 | air | asphere |
| 5 | 29.26297 | 2.677 | 1.92286 / 20.88 | element 3 |
| 6 | 66.29971 | 1 | air |  |
| 7 | 38.76689 | 4.5 | 1.437 / 95.1 | element 4 |
| 8 | -38.76689 | 2 | air |  |
| 9 | infinity | 5.284 | air | stop |
| 10 | -21.45554 | 1.31 | 1.72825 / 28.46 | element 5 |
| 11 | 21.45554 | 6.5 | 1.437 / 95.1 | element 6 |
| 12 | -21.45554 | 0.15 | air |  |
| 13 | 24.69621 | 3.7 | 1.437 / 95.1 | element 7 |
| 14 | infinity | 0.19 | air |  |
| 15 | 85.61695 | 4 | 1.6935 / 53.18 | element 8, asphere |
| 16 | -28.58745 | 1 | air | asphere |
| 17 | 33.60766 | 1.2 | 1.48749 / 70.44 | element 9 |
| 18 | 15.86058 | 22.567 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 2.994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.2499585E-05 | -5.2247782E-07 | 7.5827736E-10 | 2.9424859E-11 | -1.2641359E-13 | -6.4168218E-16 | -9.9236488E-19 |
| 4 | 0 | 3.9500628E-05 | -7.1471212E-07 | 4.4775307E-09 | -3.4821755E-10 | 8.9449453E-12 | -9.7562072E-14 | 3.5641856E-16 |
| 15 | 0 | -4.4454184E-05 | -2.1645349E-07 | 9.0651536E-09 | -6.1076738E-10 | 1.9547294E-11 | -3.6065082E-13 | 3.8208114E-15 |
| 16 | 0 | -9.1899597E-06 | -3.0060319E-07 | 5.255671E-09 | -1.1575165E-10 | 9.0109921E-13 | -6.0438657E-16 | -7.2238154E-18 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 6.4223843E-20 | -2.2366638E-22 |
| 4 | 1.0126022E-18 | -7.8646768E-21 |
| 15 | -2.1646228E-17 | 5.0478904E-20 |
| 16 | -3.2135033E-19 | 1.9706116E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.439 | mm | 0.0658 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 27.209 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
