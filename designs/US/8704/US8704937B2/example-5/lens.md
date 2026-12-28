# Miniature camera lens, 4 elements, 2.535 mm, f/2.8

- lens: US8704937B2/example-5
- source: US8704937B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.535
- f_number: 2.8
- half_field_deg: 44.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.535 mm at f/2.8, with a half field of 44.59 degrees.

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
- Half field: 44.594 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.09 | air | stop |
| 2 | 5.754 | 0.747 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -1.527 | 0.436 | air | asphere |
| 4 | -0.757 | 0.23 | 1.63469 / 23.87 | element 2, asphere |
| 5 | -2.241 | 0.05 | air | asphere |
| 6 | 443.703 | 0.763 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.01 | 0.05 | air | asphere |
| 8 | 1.077 | 0.454 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.653 | 1.313 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -21.291 | -1.3657E-01 | -1.4946E-02 | -5.6401E-01 | 4.4961E-01 | 0 | 0 |
| 3 | 1.9894 | -4.4463E-02 | -1.1963E-01 | 3.9552E-01 | -1.6226E-01 | 0 | 0 |
| 4 | -4.7855 | -7.2812E-01 | 9.7632E-01 | -3.4747E-02 | -5.2775E-01 | 2.0523E-01 | 0 |
| 5 | -13.902 | -2.1029E-01 | 2.3853E-01 | 7.8474E-03 | -1.1178E-01 | 3.4535E-02 | 0 |
| 6 | 90 | -2.1125E-01 | 3.535E-01 | -3.5115E-01 | 2.2789E-01 | -6.652E-02 | 0 |
| 7 | -2.0312 | -1.2445E-01 | 2.5404E-01 | -3.0164E-01 | 2.1973E-01 | -5.7328E-02 | 0 |
| 8 | -6.3305 | -7.5624E-02 | -3.9579E-02 | 5.4165E-02 | -2.8639E-02 | 8.3856E-03 | -1.2101E-03 |
| 9 | -2.8884 | -1.4238E-01 | 7.6812E-02 | -3.172E-02 | 8.8866E-03 | -1.4672E-03 | 9.843E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.535 | mm | 0.0101 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.594 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
