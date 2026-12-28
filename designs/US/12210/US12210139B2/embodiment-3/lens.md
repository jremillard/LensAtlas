# Wide-angle lens, 10 elements, 6.27 mm, f/1.64

- lens: US12210139B2/embodiment-3
- source: US12210139B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.27
- f_number: 1.64
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.27 mm at
f/1.64, with a half field of 50.5 degrees.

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
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.8 | 1.806 / 40.7 | element 1, asphere |
| 2 | 6.7897 | 1.563 | air | asphere |
| 3 | infinity | 3.055 | 1.923 / 18.9 | element 2 |
| 4 | -22.557 | -0.11 | air |  |
| 5 | infinity | 0.569 | air | stop |
| 6 | -8.195 | 0.8 | 1.667 / 48.4 | element 3 |
| 7 | 12.5106 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 12.5106 | 3.932 | 1.618 / 63.4 | element 5 |
| 9 | -8.0436 | 0.1 | air |  |
| 10 | 16.4748 | 4.205 | 1.693 / 53.2 | element 6, asphere |
| 11 | -10.0105 | 0.1 | air | asphere |
| 12 | 24.9928 | 3.744 | 1.804 / 46.6 | element 7 |
| 13 | -10.4251 | 0.005 | 1.514 / 38.8 | element 8 |
| 14 | -10.4251 | 0.8 | 1.847 / 23.8 | element 9 |
| 15 | 8.9635 | 1.341 | air |  |
| 16 | infinity | 1.333 | air |  |
| 17 | 11.229 | 4.778 | 1.729 / 54.7 | element 10 |
| 18 | 31.8085 | 1.5 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -98 | 2.9178E-03 | -2.30325E-04 | 1.25697E-05 | -3.81169E-07 | 4.83749E-09 |
| 2 | -0.352359 | 4.40173E-03 | -1.48213E-04 | 5.25153E-06 | 5.43564E-07 | 1.42392E-09 |
| 10 | 0.418821 | -1.88906E-04 | 3.69655E-06 | -1.54989E-07 | 5.10461E-09 | -3.47726E-11 |
| 11 | -0.601144 | 6.1264E-05 | 1.1932E-06 | 5.64151E-09 | -1.09406E-09 | 5.09945E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.27 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.74 | mm | 0.0699 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.44 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.31 | mm | 0.0585 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.55 | mm | 0.0684 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.6 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.6 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00006 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 21.68 | mm | 0.173 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
