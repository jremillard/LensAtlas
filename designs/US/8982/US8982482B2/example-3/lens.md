# Camera lens, 6 elements, 17.7 mm, f/2.89

- lens: US8982482B2/example-3
- source: US8982482B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.7
- f_number: 2.89
- half_field_deg: 34.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Wide-angle optical system, and imaging
apparatus incorporating the same". It has 6 elements and 2 aspheric surfaces. The focal length is
17.7 mm at f/2.89, with a half field of 34.71 degrees.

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
- Half field: 34.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.399 | 1.63 | 1.48749 / 70.23 | element 1 |
| 2 | 9.039 | 2.48 | air |  |
| 3 | 18.264 | 2.28 | 1.834 / 37.16 | element 2 |
| 4 | -20.687 | 0.69 | 1.56732 / 42.82 | element 3 |
| 5 | 50.027 | 1.84 | air |  |
| 6 | infinity | 4.17 | air | stop |
| 7 | -10.243 | 0.83 | 1.75211 / 25.05 | element 4 |
| 8 | 86.785 | 5.03 | 1.72916 / 54.68 | element 5 |
| 9 | -10.686 | 0.31 | air |  |
| 10 | 28.461 | 3.35 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -104.281 | 17.15 | air | asphere |
| 12 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 1.326 | 1.72221E-05 | 5.40432E-11 | 2.825E-09 |
| 11 | -124.089 | 4.96066E-05 | 8.69061E-10 | 4.18831E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.7 | mm | 0.0708 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.71 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
