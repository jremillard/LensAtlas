# Wide-angle lens, 3 elements, 1.6 mm, f/1.98

- lens: US10295787B2/example-2
- source: US10295787B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 1.98
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 3 elements
and 4 aspheric surfaces. The focal length is 1.6 mm at f/1.98, with a half field of 91 degrees.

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
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -6, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.13 | 0.6 | 1.72916 / 54.68 | element 1 |
| 2 | 4.157 | 3.95 | air |  |
| 3 | 100 | 3.67 | 1.61441 / 25.11 | element 2, asphere |
| 4 | -5.008 | 2.1 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 2.804 | 1.47 | 1.5255 / 55.2 | element 3, asphere |
| 7 | -3.019 | 2.01 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.4881E-03 | 8.68982E-05 | 0 |
| 4 | 0 | 2.16722E-03 | 0 | 0 |
| 6 | 0 | -1.48228E-02 | 0 | 0 |
| 7 | 0 | -2.3692E-03 | 1.16229E-02 | -3.17096E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.81 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, curved image surface.
