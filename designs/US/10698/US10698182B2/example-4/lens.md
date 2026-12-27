# Camera lens, 10 elements, 18.483 mm, f/2.07

- lens: US10698182B2/example-4
- source: US10698182B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.483
- f_number: 2.07
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 18.483 mm at f/2.07, with a half field of
40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.42471 | 1 | 1.59989 / 63.47 | element 1 |
| 2 | 11.49413 | 4.78 | air |  |
| 3 | 93.17708 | 2.1 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 1000.68471 | 3.1 | air | asphere |
| 5 | -74.7832 | 1.51 | 1.61752 / 33.82 | element 3 |
| 6 | 12.95945 | 4 | 1.883 / 39.22 | element 4 |
| 7 | -41.66577 | 4.1 | air |  |
| 8 | infinity | 5.4 | air | stop |
| 9 | -16.00289 | 2.085 | 1.84887 / 40.12 | element 5, asphere |
| 10 | -19.36242 | 0.797 | air | asphere |
| 11 | infinity | 4.417 | 1.72935 / 55.03 | element 6 |
| 12 | -11.20607 | 0.78 | 1.70001 / 30 | element 7 |
| 13 | -103.67252 | 3.5 | 1.83481 / 42.74 | element 8 |
| 14 | -14.22663 | 2 | air |  |
| 15 | 147.60498 | 0.54 | 1.69895 / 30.13 | element 9 |
| 16 | 20.45482 | 6.148 | air |  |
| 17 | 118.18665 | 2.5 | 1.5168 / 64.2 | element 10 |
| 18 | infinity | 11.012 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.2174202E-04 | -9.2161559E-04 | 5.1042582E-04 | -1.2519104E-04 | 2.193108E-06 | 5.4196751E-06 | -8.4148016E-07 |
| 4 | 0 | -5.2686881E-19 | -2.3260504E-04 | 2.2113295E-04 | -7.2523698E-05 | 4.4137755E-06 | 3.1106724E-06 | -6.4844546E-07 |
| 9 | 0 | 2.5097885E-05 | 1.1218493E-04 | -4.6760138E-05 | 3.6031913E-05 | -4.141355E-06 | -2.7810216E-06 | 6.8381498E-07 |
| 10 | 0 | 3.5069803E-04 | 9.2599229E-06 | 1.8871826E-05 | 3.8051408E-05 | -9.9827729E-06 | -2.5784723E-06 | 1.2392265E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.5655265E-08 | 2.4948952E-08 | -5.8216699E-10 | -3.0871239E-10 | 1.9774094E-11 | 1.7121618E-12 | -1.5725514E-13 |
| 4 | -2.8208521E-08 | 1.8918889E-08 | -7.7178543E-10 | -2.4276274E-10 | 1.9636955E-11 | 1.3827422E-12 | -1.5701375E-13 |
| 9 | 1.1076964E-07 | -4.8176202E-08 | -9.0156038E-10 | 1.8860139E-09 | -9.6055485E-11 | -4.0214853E-11 | 2.5143886E-12 |
| 10 | 5.4863502E-08 | -7.6241831E-08 | 2.8349191E-09 | 2.6411259E-09 | -2.0925451E-10 | -5.2977436E-11 | 5.5946976E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -3.3126918E-15 | 4.0595835E-16 | 0 | 0 |
| 4 | -2.5363047E-15 | 4.1450056E-16 | 0 | 0 |
| 9 | 5.1199341E-13 | 5.5881798E-14 | -2.4768068E-14 | 1.5911345E-15 |
| 10 | 5.6269985E-13 | -6.8949394E-14 | -2.6493877E-15 | 3.5100822E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.483 | mm | 0.0739 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.89 | mm | 0.0556 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 15.5423). The patent means something else, or the number was misread.
