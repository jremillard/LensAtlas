# Wide-angle lens, 6 elements, 10 mm, f/2

- lens: US8237842B2/example-5
- source: US8237842B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 6 elements and one aspheric surface. The focal length is 10 mm at f/2,
with a half field of 75 degrees.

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
| 1 | 58.8735 | 5.17346 | 1.700394 / 53.868 | element 1 |
| 2 | 15.52039 | 16.81376 | air |  |
| 3 | 627.2788 | 4.31122 | 1.508385 / 64.14 | element 2 |
| 4 | 11.67276 | 6.46683 | air |  |
| 5 | 28.05962 | 16.38264 | 1.778828 / 25.426 | element 3 |
| 6 | -28.05962 | 0.43112 | air |  |
| 7 | infinity | 2.15561 | air | stop |
| 8 | infinity | 4.31122 | 1.778828 / 25.426 | element 4 |
| 9 | 14.00909 | 13.36478 | 1.629519 / 60.077 | element 5 |
| 10 | -37.86187 | 0.86224 | air | asphere |
| 11 | 34.08571 | 8.62244 | 1.788074 / 46.571 | element 6 |
| 12 | infinity | 18.10719 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 10 | 0 | 5.5E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 12.48 | mm | 0.25 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
