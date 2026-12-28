# Camera lens, 4 elements, 3.39 mm, f/2.02

- lens: US10983308B2/example-8
- source: US10983308B2
- example: Numerical Example 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.02
- half_field_deg: 36.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 2 aspheric surfaces. The focal length is 3.39 mm at
f/2.02, with a half field of 36.57 degrees.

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
- Half field: 36.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6387 | 1.55 | 1.81 / 41 | element 1 |
| 2 | 1.5314 | 1.3 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | -5.2473 | 2.4 | 1.59349 / 67 | element 2 |
| 5 | -2.9041 | 0.1 | air |  |
| 6 | 4.8291 | 1.5 | 1.94595 / 18 | element 3 |
| 7 | 3 | 3.1 | 1.4971 / 81.5 | element 4 |
| 8 | -3.0735 | 3.2817 | air | asphere |
| 9 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.410472 | 2.05437E-02 | -9.08418E-03 | 1.0036E-02 |
| 8 | -0.584187 | 3.94778E-03 | 1.39624E-04 | -2.7238E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.57 deg | 2.2465 | mm | 0.0449 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
