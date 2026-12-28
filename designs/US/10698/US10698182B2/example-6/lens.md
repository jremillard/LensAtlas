# Camera lens, 10 elements, 19.701 mm, f/2.41

- lens: US10698182B2/example-6
- source: US10698182B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.701
- f_number: 2.41
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 19.701 mm at f/2.41, with a half field of
40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.90973 | 1 | 1.52001 / 65.53 | element 1 |
| 2 | 13.06874 | 6.18 | air |  |
| 3 | 499.81563 | 2.7 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -696.53325 | 3.5 | air | asphere |
| 5 | -164.13825 | 1.51 | 1.64769 / 33.79 | element 3 |
| 6 | 15.09837 | 4.987 | 1.883 / 39.22 | element 4 |
| 7 | -31.67425 | 4.764 | air |  |
| 8 | infinity | 3 | air | stop |
| 9 | -14.09474 | 2.085 | 1.9027 / 31 | element 5, asphere |
| 10 | -62.13755 | 0.146 | air | asphere |
| 11 | infinity | 3.326 | 1.6968 / 55.53 | element 6 |
| 12 | -13.54028 | 0.62 | 1.58144 / 40.75 | element 7 |
| 13 | 55.54296 | 4.615 | 1.7725 / 49.6 | element 8 |
| 14 | -13.73764 | 4.442 | air |  |
| 15 | -71.42398 | 0.54 | 1.74 / 28.3 | element 9 |
| 16 | 96.74591 | 8.97 | air |  |
| 17 | 46.52944 | 2.4 | 1.618 / 63.33 | element 10 |
| 18 | 499.93533 | 11.149 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.2587391E-04 | -6.5383815E-04 | 3.2210469E-04 | -8.4832763E-05 | 7.8868936E-06 | 1.6521319E-06 | -5.4869273E-07 |
| 4 | 0 | 0 | -2.1162146E-05 | 5.9237633E-05 | -2.9523893E-05 | 5.4782331E-06 | 2.3676731E-07 | -2.5820094E-07 |
| 9 | 0 | 2.5097885E-05 | 3.1024871E-04 | -9.0497954E-05 | 3.4785939E-05 | -2.954107E-06 | -2.8268852E-06 | 6.5043239E-07 |
| 10 | 0 | 3.5069803E-04 | 9.7318891E-05 | 8.3579223E-07 | 3.7140023E-05 | -1.0284337E-05 | -2.5921854E-06 | 1.2428621E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.7154653E-08 | 7.2811294E-09 | -1.4596936E-09 | 3.4619902E-11 | 1.3531937E-11 | -1.2297482E-12 | -1.4231022E-14 |
| 4 | 3.0514338E-08 | 2.4324978E-09 | -8.4715155E-10 | 4.1379927E-11 | 7.1367844E-12 | -9.0017291E-13 | 1.566758E-15 |
| 9 | 1.0752534E-07 | -4.7850328E-08 | -7.5047572E-10 | 1.9095988E-09 | -9.4465978E-11 | -4.0324786E-11 | 2.369923E-12 |
| 10 | 5.5700502E-08 | -7.6201919E-08 | 2.8323988E-09 | 2.6397442E-09 | -2.0928279E-10 | -5.2972223E-11 | 5.592687E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 6.1448417E-15 | -2.192328E-16 | 0 | 0 |
| 4 | 4.5185527E-15 | -1.9304191E-16 | 0 | 0 |
| 9 | 4.7071204E-13 | 4.6207513E-14 | -1.9641439E-14 | 1.1879499E-15 |
| 10 | 5.617978E-13 | -6.9039557E-14 | -2.5566473E-15 | 3.4290344E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.701 | mm | 0.0788 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.03 | mm | 0.0561 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
