# Wide-angle lens, 6 elements, 2.735 mm, f/1.4

- lens: US9753259B2/embodiment-2
- source: US9753259B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.735
- f_number: 1.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 2.735 mm at f/1.4,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.68576 | 1.925649 | 1.51633 / 64.1 | element 1 |
| 2 | 10.23352 | 6.73208 | air |  |
| 3 | -87.4711 | 2.680546 | 1.565 / 58 | element 2, asphere |
| 4 | 4.29011 | 3.15605 | air | asphere |
| 5 | 16.43326 | 2.71495 | 1.65 / 21.4 | element 3, asphere |
| 6 | -28.8397 | 9.284019 | air | asphere |
| 7 | infinity | 0.965764 | air | stop |
| 8 | 10.60194 | 4.246021 | 1.497 / 81.61 | element 4 |
| 9 | -6.4705 | 0 | air |  |
| 10 | -6.4705 | 0.3 | 2.00178 / 19.32 | element 5 |
| 11 | -9.25725 | 1.936724 | air |  |
| 12 | 7.51081 | 8.536279 | 1.565 / 58 | element 6, asphere |
| 13 | 84.39847 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.67751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.569562 | 1.21609E-05 | -7.5734E-07 | 2.15335E-09 | -1.8173E-11 |
| 4 | -0.726312 | -2.24545E-04 | 2.35611E-06 | 4.21195E-08 | -4.71613E-09 |
| 5 | -0.468219 | 1.70195E-04 | 3.18952E-06 | 2.51224E-08 | 1.58208E-09 |
| 6 | -35.841629 | -2.22348E-05 | 1.33616E-06 | 3.89089E-08 | 7.32386E-10 |
| 12 | -0.647875 | -5.26069E-05 | -1.40961E-07 | -1.84368E-09 | -2.59433E-09 |
| 13 | 50 | 2.50535E-03 | -2.35354E-05 | 3.01405E-06 | -2.23096E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.735 | mm | 0.0109 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.7643 | mm | 0.19 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.13993 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.3597 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.794 | mm | 0.0704 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.4555 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.9846 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 16.4947), `f_element5` (calculated -22.6778): element
  of n=1.65 or 2.00 gives a focal length about 0.6-2% longer than printed, consistently; the printed
  value fits an index at 555 nm, not the listed one.
