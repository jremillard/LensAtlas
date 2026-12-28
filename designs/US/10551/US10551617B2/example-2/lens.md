# Miniature camera lens, 3 elements, 3.26 mm, f/1.81

- lens: US10551617B2/example-2
- source: US10551617B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 1.81
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus which
corrects chromatic aberration in a wide wavelength range, and capsule endoscope". It has 3 elements
and 4 aspheric surfaces. The focal length is 3.26 mm at f/1.81, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -4.664, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.374 | 1.84 | 1.497 / 81.54 | element 1, asphere |
| 3 | 6.85 | 0.3 | 1.63387 / 23.38 | element 2, asphere |
| 4 | 1.549 | 2.45 | 1.7432 / 49.29 | element 3, asphere |
| 5 | -7.047 | 1.03 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.134 | 8.6777E-03 | -9.9246E-04 | 1.15814E-03 |
| 3 | 2.721 | 1.08845E-02 | -2.12218E-02 | 0 |
| 4 | -1.754 | -4.11515E-02 | 2.70527E-02 | -7.55573E-03 |
| 5 | -43.536 | -4.97411E-04 | 3.08807E-03 | -4.63179E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.03 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: curved image surface.
