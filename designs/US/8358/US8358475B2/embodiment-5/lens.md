# Miniature camera lens, 4 elements, 3.31 mm, f/2.65

- lens: US8358475B2/embodiment-5
- source: US8358475B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 2.65
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.31 mm at f/2.65, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.49555 | 0.491 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.98653 | 0.071 | air | asphere |
| 3 | infinity | 0.005 | air | stop |
| 4 | 1.90937 | 0.359 | 1.544 / 55.9 | element 2, asphere |
| 5 | 6.0269 | 0.855 | air | asphere |
| 6 | -1.22212 | 0.413 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.25872 | 0.07 | air | asphere |
| 8 | 1.37163 | 0.759 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.17538 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.38182 | -4.41652E-02 | -4.35099E-03 | 6.87866E-02 | -2.80647E-01 | 2.87005E-01 | -4.96093E-02 | -9.27377E-02 |
| 2 | 9.6763 | -4.51161E-01 | 8.85396E-02 | 1.60481E-01 | -4.94451E-01 | 3.62039E-01 | -2.8346E-01 | 1.96849E-01 |
| 4 | 5.4267 | -4.85966E-01 | -1.39199E-01 | 1.24401E-01 | -9.82581E-01 | 5.3744E-01 | -5.16978E-01 | 5.99524E-01 |
| 5 | -1 | -2.69095E-02 | -4.04797E-01 | 6.28661E-01 | -8.45773E-01 | 3.62419E-01 | 2.75226E-01 | -2.09722E-01 |
| 6 | -14.2737 | -4.46437E-01 | 5.44213E-01 | -5.81761E-01 | 3.43269E-01 | -8.56564E-02 | 1.16742E-02 | -3.50206E-02 |
| 7 | -0.599452 | -1.53163E-01 | 2.14348E-01 | -1.58508E-01 | 1.14047E-01 | 1.02177E-02 | -4.06413E-02 | 1.08455E-02 |
| 8 | -12.9161 | -9.37247E-02 | 3.71949E-02 | -6.27375E-03 | 4.91144E-04 | -7.63461E-05 | -2.41887E-05 | 6.13301E-06 |
| 9 | -5.0343 | -7.06039E-02 | 2.11793E-02 | -5.99503E-03 | 9.80392E-04 | -3.54497E-05 | -1.2708E-05 | 1.02081E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.63 | mm | 0.165 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.95 | mm | 0.208 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.6 | mm | 0.333 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
