# Camera lens, 8 elements, 19.7 mm, f/2.58

- lens: US9201224B2/embodiment-5
- source: US9201224B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.7
- f_number: 2.58
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Projector zoom lens and projector". It has 8
elements and 2 aspheric surfaces. The focal length is 19.7 mm at f/2.58, with a half field of 29.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.02 | 5 | 1.8348 / 42.7 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 46.528 | 2.67 | 1.6188 / 63.9 | element 2 |
| 4 | 24.644 | 7.86 | air | asphere |
| 5 | -90.491 | 2 | 1.6477 / 33.8 | element 3 |
| 6 | 20.529 | 10.56 | air |  |
| 7 | 34.332 | 3 | 1.9229 / 20.9 | element 4 |
| 8 | 57.833 | 26.59 | air |  |
| 9 | 22.343 | 5.35 | 1.5928 / 68.6 | element 5 |
| 10 | 92.54 | 0.1 | air |  |
| 11 | 22.343 | 5.35 | 1.5928 / 68.6 | element 6 |
| 12 | 92.54 | 6.25 | air |  |
| 13 | -40.887 | 1.39 | 1.8211 / 24.1 | element 7 |
| 14 | 38.392 | 2.72 | air | asphere |
| 15 | 80.099 | 2.66 | 1.6385 / 55.4 | element 8 |
| 16 | -23.408 | 27.41 | air |  |
| 17 | infinity | 1 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.0148E-06 | -5.9857E-10 | -6.9641E-11 | 1.9627E-13 | -5.279E-16 |
| 14 | 0 | 6.0332E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.7 | mm | 0.0788 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
