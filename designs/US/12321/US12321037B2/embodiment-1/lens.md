# Wide-angle lens, 5 elements, 0.965 mm, f/2.1

- lens: US12321037B2/embodiment-1
- source: US12321037B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.965
- f_number: 2.1
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, camera
module, and automobile". It has 5 elements and 8 aspheric surfaces. The focal length is 0.965 mm at
f/2.1, with a half field of 92.5 degrees.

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
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16 | 1.25 | 1.773 / 49.62 | element 1 |
| 2 | 3.28 | 2.406 | air |  |
| 3 | -45 | 0.8 | 1.545 / 56 | element 2, asphere |
| 4 | 1.363 | 0.877 | air | asphere |
| 5 | 4.109 | 3.5 | 1.661 / 20.37 | element 3, asphere |
| 6 | -10.41 | 1.528 | air | asphere |
| 7 | infinity | 0.65 | air | stop |
| 8 | 2.269 | 1.764 | 1.545 / 56 | element 4, asphere |
| 9 | -1.535 | 0.07 | air | asphere |
| 10 | -1.748 | 1.654 | 1.661 / 20.37 | element 5, asphere |
| 11 | -3.425 | 0.4 | air | asphere |
| 12 | infinity | 0.4 | 1.523 / 55 |  |
| 13 | infinity | 1.075 | air |  |
| 14 | infinity | 0.4 | 1.523 / 55 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.72E-04 | -4.6E-04 | 2.53E-05 | -2.04E-09 |
| 4 | -0.79 | -3.98E-02 | 9.05E-03 | -2.37E-03 | 1.59E-04 |
| 5 | 1.81 | -1.4E-02 | 4.6E-03 | -7.6E-04 | -6.05E-06 |
| 6 | 29.3 | 3.96E-03 | 4.1E-03 | -1.44E-03 | 3.06E-04 |
| 8 | 0 | -1.81E-03 | 1.64E-03 | 0 | 0 |
| 9 | 0 | 5.13E-02 | 1.83E-02 | 0 | 0 |
| 10 | 0.329 | 7.34E-03 | 1.64E-02 | 7.78E-03 | -3.03E-03 |
| 11 | 0 | 4.54E-03 | 3.96E-03 | 7.45E-04 | 2.89E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.965 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.554 | mm | 0.0444 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.405 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.875 | mm | 0.039 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.003 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.823 | mm | 0.0706 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 4.93001): printed 4.875 vs 4.930 from the printed
  radii, thickness and index.
