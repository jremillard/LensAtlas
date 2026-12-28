# Wide-angle lens, 3 elements, 0.235 mm, f/2.88

- lens: US12276863B2/example-2
- source: US12276863B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.235
- f_number: 2.88
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 3 elements and 3 aspheric surfaces. The focal length is 0.235 mm at f/2.88, with
a half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.01 | 1.51 / 57.5 | element 1 |
| 3 | 0.118 | 0.14 | air | asphere |
| 4 | 0.16 | 0.1 | 1.56318 / 39.6 | element 2, asphere |
| 5 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.09 | air | stop |
| 7 | 0.232 | 0.06 | 1.51 / 57.5 | element 3, asphere |
| 8 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.811341 | -1.78031E+01 | 1.00708E+03 | 3.94833E+03 | -2.8587E+06 | 5.07388E+07 |
| 4 | -5.24295 | 1.20898E+02 | -4.98544E+03 | 1.15921E+05 | -3.0041E+06 | 3.92272E+07 |
| 7 | -18.056 | 4.34353E+01 | -1.72697E+03 | -5.87235E+04 | 7.12574E+06 | -1.59311E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.235 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.23 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.283 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.455 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.0 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Focused at the printed object distance of 10 mm; with the printed BF of 0.02 the on-axis image is
  slightly less sharp than for an object at 5 mm.
