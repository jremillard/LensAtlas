# Wide-angle lens, 3 elements, 1.4 mm, f/2.4

- lens: US9201214B2/example-19
- source: US9201214B2
- example: Example 19, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.4
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 3 elements with spherical surfaces only. The focal length is 1.4 mm at f/2.4, with a half field
of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.13785 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.5336 | 1.0449 | 1.6779 / 55.3 | element 1 |
| 2 | 3.0924 | 1.52 | air |  |
| 3 | 9.9348 | 3.0824 | 1.69542 / 21.9 | element 2, conic |
| 4 | 50 | 0.2757 | air | , conic |
| 5 | infinity | 0.2116 | air |  |
| 6 | -7.6926 | 1.5673 | 1.53391 / 55.9 | element 3 |
| 7 | -1.0327 | 0.5224 | air | conic |
| 8 | infinity | 0.5224 | 1.5168 / 64.2 |  |
| 9 | infinity | 1.7582 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -414.7468 |
| 4 | -731625680002 |
| 7 | -1.69436608 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
