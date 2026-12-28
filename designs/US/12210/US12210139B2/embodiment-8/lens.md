# Wide-angle lens, 10 elements, 6.04 mm, f/1.72

- lens: US12210139B2/embodiment-8
- source: US12210139B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.04
- f_number: 1.72
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.04 mm at
f/1.72, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.6571 | 0.7 | 1.693 / 53.2 | element 1, asphere |
| 2 | 4.7898 | 1.262 | air | asphere |
| 3 | 14.5729 | 3.2 | 2.001 / 25.4 | element 2 |
| 4 | 97.3178 | 0.194 | air |  |
| 5 | infinity | 0.399 | air | stop |
| 6 | -7.2385 | 1.2 | 1.723 / 38 | element 3 |
| 7 | 15.0713 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 15.0713 | 2.556 | 1.713 / 53.9 | element 5 |
| 9 | -8.3557 | 0.635 | air |  |
| 10 | infinity | -0.535 | air |  |
| 11 | 13.2339 | 4.828 | 1.693 / 53.2 | element 6, asphere |
| 12 | -8.3706 | 0.1 | air | asphere |
| 13 | 43.967 | 3.802 | 1.729 / 54.7 | element 7 |
| 14 | -6.9378 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -6.9378 | 1.611 | 1.847 / 23.8 | element 9 |
| 16 | 69.2926 | 0.399 | air |  |
| 17 | -144.9275 | 4.782 | 1.564 / 60.8 | element 10 |
| 18 | infinity | 1.5 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 31.5559 | 1.93084E-03 | -1.76036E-04 | 9.74962E-06 | -2.82761E-07 | 3.22836E-09 |
| 2 | -1.06398 | 3.729E-03 | 4.68685E-06 | -1.80447E-05 | 2.68157E-06 | -6.93391E-08 |
| 11 | 3.19431 | -2.51288E-04 | 1.09754E-05 | -5.45247E-07 | 2.46513E-08 | -3.77266E-10 |
| 12 | -0.315105 | 3.55318E-04 | 3.40957E-06 | 4.57619E-07 | -1.97328E-08 | 6.21348E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.04 | mm | 0.0242 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.8 | mm | 0.134 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.61 | mm | 0.0529 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.9 | mm | 0.0632 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.14 | mm | 0.0651 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.49 | mm | 0.0679 | printed | TABLE-US-00021 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00021 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -257.02 | mm | 2.06 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
