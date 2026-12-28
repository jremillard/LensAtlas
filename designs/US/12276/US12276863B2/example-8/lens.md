# Wide-angle lens, 3 elements, 0.215 mm, f/2.91

- lens: US12276863B2/example-8
- source: US12276863B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.215
- f_number: 2.91
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 3 elements and 3 aspheric surfaces. The focal length is 0.215 mm at f/2.91, with
a half field of 59.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.045 | 1.5229 / 50.3 | element 1 |
| 3 | 0.0984 | 0.125 | air | asphere |
| 4 | 0.1397 | 0.138 | 1.5229 / 50.3 | element 2, asphere |
| 5 | infinity | 0.1 | 1.5168 / 64.2 | stop |
| 6 | infinity | 0.033 | air |  |
| 7 | 0.2093 | 0.071 | 1.5229 / 50.3 | element 3, asphere |
| 8 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -12.3301 | 7.56038E+02 | -1.22104E+05 | 1.32431E+07 | -8.55926E+08 | 2.9128E+10 | -4.02217E+11 |
| 4 | -3.52848 | 1.55637E+02 | -1.82661E+04 | 3.72846E+06 | -6.48173E+08 | 5.88096E+10 | -2.17851E+12 |
| 7 | -49.9166 | 2.46197E+02 | -4.89127E+04 | 5.577E+06 | -3.64668E+08 | 1.25259E+10 | -1.75004E+11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.215 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.188 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.267 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.4 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.7 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
