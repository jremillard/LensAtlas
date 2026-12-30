# Wide-angle lens, 3 elements, 0.565 mm, f/2.75

- lens: US12276863B2/example-7
- source: US12276863B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.565
- f_number: 2.75
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 3 elements and 3 aspheric surfaces. The focal length is 0.565 mm at f/2.75, with
a half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.24 | 1.5168 / 64.2 | |
| 2 | infinity | 0.176 | 1.5229 / 50.3 | element 1 |
| 3 | 0.2457 | 0.341 | air | asphere |
| 4 | 0.2957 | 0.418 | 1.5229 / 50.3 | element 2, asphere |
| 5 | infinity | 0.3 | 1.5168 / 64.2 | |
| 6 | infinity | 0.122 | air | stop |
| 7 | 0.7245 | 0.135 | 1.5229 / 50.3 | element 3, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | |
| 9 | infinity | 0.553 | 1.5168 / 64.2 | |
| 10 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.82995E+00 | 1.95941E+00 | -9.41015E+00 | 1.22664E+01 | -1.03796E+01 | 2.50580E+01 | -1.99537E+01 |
| 4 | -2.78973E+00 | 7.70474E+00 | -7.05350E+01 | 6.41973E+02 | -4.32391E+03 | 1.49156E+04 | -1.96470E+04 |
| 7 | -4.43879E+01 | 3.13426E+00 | -4.10059E+01 | 3.38398E+02 | -1.58008E+03 | 3.73365E+03 | -3.53936E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.565 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 3 stands in the text without its power of ten ("1.22664e"). It is taken as
  1.22664E+01, which fits the terms next to it.
