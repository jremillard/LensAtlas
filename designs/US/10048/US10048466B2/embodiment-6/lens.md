# Wide-angle lens, 6 elements, 2.54 mm, f/2.8

- lens: US10048466B2/embodiment-6
- source: US10048466B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.8
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 4 aspheric surfaces.
The focal length is 2.54 mm at f/2.8, with a half field of 75 degrees.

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
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.529 | 1.735 | 1.729 / 54.5 | element 1 |
| 2 | 3.075 | 2.869 | air |  |
| 3 | -7.179 | 2.4 | 1.634 / 23.8 | element 2, asphere |
| 4 | -16.024 | 0.831 | air | asphere |
| 5 | 6.17 | 3.213 | 1.847 / 23.8 | element 3 |
| 6 | 4.426 | 0.125 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.005 | 2.868 | 1.754 / 52.3 | element 4 |
| 9 | -6.25 | 0.1 | air |  |
| 10 | 6.582 | 3.198 | 1.62 / 60.3 | element 5 |
| 11 | -4.037 | 0.08 | air |  |
| 12 | -3.776 | 0.42 | 1.66 / 20.4 | element 6, asphere |
| 13 | 192.059 | 0.758 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 2.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -6.3753 | 6.7133E-04 | 8.337E-05 | -2.3139E-06 |
| 4 | -2.803 | 3.1591E-03 | 9.56E-05 | -3.2671E-06 |
| 12 | 0.63102 | 3.2602E-03 | 2.4882E-04 | 0 |
| 13 | 20 | 2.2761E-03 | 2.6539E-04 | -6.9401E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.18 | mm | 0.0414 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.93 | mm | 0.183 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -119.19 | mm | 0.954 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
