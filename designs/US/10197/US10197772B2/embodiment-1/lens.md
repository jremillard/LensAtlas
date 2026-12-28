# Camera lens, 5 elements, 5.19 mm, f/1.68

- lens: US10197772B2/embodiment-1
- source: US10197772B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 1.68
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 5.19 mm at f/1.68, with a half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.278 | 1 | 1.603 / 60.7 | element 1 |
| 2 | 4.848 | 8.015 | air |  |
| 3 | -3.912 | 1.531 | 1.534 / 55.9 | element 2, asphere |
| 4 | -3.804 | 0.333 | air | asphere |
| 5 | infinity | -0.253 | air | stop |
| 6 | 11.276 | 2.015 | 1.603 / 60.7 | element 3 |
| 7 | -63.882 | 2.612 | air |  |
| 8 | 8.109 | 3.306 | 1.534 / 55.9 | element 4, asphere |
| 9 | -2.537 | 0.166 | air | asphere |
| 10 | -2.068 | 1.172 | 1.639 / 23.5 | element 5, asphere |
| 11 | -7.651 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 2.856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.29378 | 2.594E-03 | 1.4973E-04 | 0 | 0 |
| 4 | -0.91087 | 1.3391E-03 | 5.5625E-05 | 0 | 0 |
| 8 | 2.189 | 3.0694E-03 | -2.0427E-04 | 1.1181E-05 | -8.0367E-07 |
| 9 | -6.8122 | 6.4202E-04 | -1.8832E-04 | 1.4197E-05 | -4.7856E-07 |
| 10 | -5.187 | 1.9672E-03 | -1.9953E-05 | 1.6046E-06 | 2.2399E-07 |
| 11 | -41.064 | 6.5788E-03 | -4.5596E-05 | 3.2842E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.25 | mm | 0.09 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 43.52 | mm | 0.348 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.05 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
