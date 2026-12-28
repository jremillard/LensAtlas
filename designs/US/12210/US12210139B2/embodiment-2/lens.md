# Wide-angle lens, 9 elements, 6.32 mm, f/1.64

- lens: US12210139B2/embodiment-2
- source: US12210139B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.32
- f_number: 1.64
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 9 elements and 4 aspheric surfaces. The focal length is 6.32 mm at
f/1.64, with a half field of 50.2 degrees.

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
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.85 | 1.806 / 40.7 | element 1, asphere |
| 2 | 7.1677 | 1.82 | air | asphere |
| 3 | -42.8162 | 2.35 | 1.923 / 18.9 | element 2 |
| 4 | -16.5684 | -0.08 | air |  |
| 5 | infinity | 0.57 | air | stop |
| 6 | -7.2972 | 2.47 | 1.603 / 38 | element 3 |
| 7 | -26.6754 | 0.1 | air |  |
| 8 | -38.7315 | 2.55 | 1.618 / 63.4 | element 4 |
| 9 | -8.2035 | 0.05 | air |  |
| 10 | 16.1985 | 4.5 | 1.693 / 53.2 | element 5, asphere |
| 11 | -10.8773 | 0.1 | air | asphere |
| 12 | 25.9554 | 3.56 | 1.804 / 46.6 | element 6 |
| 13 | -10.3359 | 0.005 | 1.514 / 38.8 | element 7 |
| 14 | -10.3359 | 0.8 | 1.847 / 23.8 | element 8 |
| 15 | 8.7044 | 1.418 | air |  |
| 16 | infinity | 0.902 | air |  |
| 17 | 10.7647 | 5.21 | 1.62 / 60.4 | element 9 |
| 18 | 46.9723 | 0.9 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 1.024 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 34.1416 | 2.93159E-03 | -2.15409E-04 | 1.15875E-05 | -3.57156E-07 | 4.76082E-09 |
| 2 | -0.0543988 | 4.36817E-03 | -1.64784E-04 | 1.20697E-05 | -2.4883E-07 | 3.43113E-08 |
| 10 | 0.259819 | -1.50282E-04 | 2.16338E-06 | -4.52765E-08 | 1.46568E-09 | -4.88155E-12 |
| 11 | 0.000278237 | 1.60479E-04 | 9.3743E-07 | 2.08952E-08 | -5.24604E-10 | 2.15245E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.32 | mm | 0.0253 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.08 | mm | 0.225 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.49 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.32 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.07 | mm | 0.0806 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.61 | mm | 0.0769 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 21.33 | mm | 0.171 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
