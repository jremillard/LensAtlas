# Camera lens, 5 elements, 5.49 mm, f/1.53

- lens: US10197772B2/embodiment-8
- source: US10197772B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 1.53
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 5.49 mm at f/1.53, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.15 | 1.291 | 1.883 / 40.8 | element 1 |
| 2 | -57.808 | 3.592 | air |  |
| 3 | -2.853 | 2.042 | 1.639 / 23.5 | element 2, asphere |
| 4 | -12.035 | 0.08 | air | asphere |
| 5 | 29.824 | 3.98 | 1.834 / 37.3 | element 3 |
| 6 | -5.705 | -0.338 | air |  |
| 7 | infinity | 2.938 | air | stop |
| 8 | 14.113 | 2.973 | 1.534 / 55.9 | element 4, asphere |
| 9 | -1.491 | 0.28 | air | asphere |
| 10 | -0.952 | 0.8 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.007 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.9974 | 2.6023E-03 | -1.3231E-04 | 0 | 0 |
| 4 | 11.853 | 1.1932E-02 | -7.537E-05 | 0 | 0 |
| 8 | 10.511 | 2.0596E-03 | 1.2859E-05 | -1.3837E-05 | 8.9429E-07 |
| 9 | -4.7531 | -4.8626E-03 | 1.7037E-04 | -6.3155E-06 | 5.0382E-06 |
| 10 | -3.3244 | -5.7811E-05 | -6.5332E-04 | 1.2759E-04 | -2.4531E-06 |
| 11 | -8.2065 | 1.9934E-04 | 2.4154E-04 | 1.1865E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.022 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.15 | mm | 0.225 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.41 | mm | 0.0513 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.05 | mm | 0.0484 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
