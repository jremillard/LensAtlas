# Camera lens, 5 elements, 5.08 mm, f/1.75

- lens: US10197772B2/embodiment-6
- source: US10197772B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 1.75
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 5.08 mm at f/1.75, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.807 | 1 | 1.603 / 60.7 | element 1 |
| 2 | 4.512 | 5.427 | air |  |
| 3 | -3.27 | 2.579 | 1.559 / 40.4 | element 2, asphere |
| 4 | -5.447 | 0.541 | air | asphere |
| 5 | infinity | -0.431 | air | stop |
| 6 | 7.263 | 2.382 | 1.603 / 60.7 | element 3 |
| 7 | 47.619 | 2.805 | air |  |
| 8 | 4.951 | 3.549 | 1.534 / 55.9 | element 4, asphere |
| 9 | -4.436 | 0.089 | air | asphere |
| 10 | -6.82 | 1.493 | 1.671 / 19.5 | element 5, asphere |
| 11 | 15.842 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 2.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.55107 | 3.5461E-03 | 6.6307E-05 | 0 | 0 |
| 4 | -0.67949 | 1.4807E-03 | 2.6607E-05 | 0 | 0 |
| 8 | -0.28242 | 5.5168E-04 | -4.5495E-05 | 2.6782E-06 | -1.8308E-07 |
| 9 | -5.1229 | -1.1575E-04 | 1.4559E-04 | -1.1339E-05 | 3.3665E-07 |
| 10 | -5.6729 | -1.2436E-03 | 2.9696E-04 | -1.563E-05 | 5.0819E-07 |
| 11 | -99 | 2.2439E-03 | 1.6534E-04 | 1.0305E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.66 | mm | 0.109 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.45 | mm | 0.204 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.9 | mm | 0.111 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.92 | mm | 0.0554 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
