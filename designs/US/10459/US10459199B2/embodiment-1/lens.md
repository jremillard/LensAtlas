# Wide-angle lens, 5 elements, 1.63 mm, f/2

- lens: US10459199B2/embodiment-1
- source: US10459199B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 2
- half_field_deg: 86.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 8 aspheric surfaces. The focal length is 1.63 mm
at f/2, with a half field of 86.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 28.126 | 0.711 | 1.73 / 54.7 | element 1 |
| 3 | 2.918 | 1.359 | air |  |
| 4 | -8.841 | 2.058 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.874 | 0.657 | air | asphere |
| 6 | infinity | 0.295 | air | stop |
| 7 | 3.066 | 1.411 | 1.544 / 56 | element 3, asphere |
| 8 | -1.681 | 0.274 | air | asphere |
| 9 | -0.532 | 0.469 | 1.65 / 21.4 | element 4, asphere |
| 10 | -1.143 | 0.035 | air | asphere |
| 11 | 1.421 | 1.083 | 1.544 / 56 | element 5, asphere |
| 12 | 88.786 | 0.586 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.624 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -8.1978 | 1.7458E-03 | -1.8388E-03 | 2.0937E-04 | 4.1645E-06 | -3.5915E-06 | 3.3508E-07 |
| 5 | -14.373 | -1.6509E-02 | 2.3696E-03 | 2.6542E-04 | -8.9985E-05 | -3.3684E-05 | 1.0025E-05 |
| 7 | -20.99 | 9.6891E-02 | -1.0359E-01 | 1.2083E-01 | -1.7708E-01 | 1.5879E-01 | -7.0795E-02 |
| 8 | -3.1654 | -1.0692E-01 | 5.1913E-02 | -8.0712E-02 | 2.1738E-02 | 1.6455E-02 | -8.4674E-03 |
| 9 | -2.1905 | -1.3549E-01 | 2.2408E-01 | -1.4102E-01 | 3.2205E-02 | -3.3287E-03 | 2.647E-03 |
| 10 | -4.1966 | -4.5439E-02 | 6.1835E-02 | 2.9151E-03 | -2.2867E-03 | -3.5513E-03 | 1.2338E-03 |
| 11 | -5.944 | -4.3392E-03 | 8.1752E-03 | -5.6496E-03 | 1.219E-03 | -1.655E-05 | -2.785E-05 |
| 12 | -500 | 2.9289E-02 | -1.0433E-02 | 8.8123E-04 | -1.067E-04 | 3.4525E-05 | -7.4684E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.05 | mm | 0.0724 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
