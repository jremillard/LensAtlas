# Wide-angle lens, 3 elements, 1.33 mm, f/2.8

- lens: US9201214B2/example-20
- source: US9201214B2
- example: Example 20, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.8
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 3 elements with spherical surfaces only. The focal length is 1.33 mm at f/2.8, with a half field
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
- Stop: 0.06 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.0929 | 1.0004 | 1.804 / 46.6 | element 1 |
| 2 | 2.7735 | 1.55 | air |  |
| 3 | 2.9104 | 2 | 1.67746 / 22.4 | element 2, conic |
| 4 | 100 | 0.12 | air | , conic |
| 5 | infinity | 0.2068 | air |  |
| 6 | -2.721 | 1.5024 | 1.53391 / 55.9 | element 3 |
| 7 | -0.8632 | 0.5 | air | conic |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 1.2729 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -5.9763058 |
| 4 | -287419530002 |
| 7 | -1.68966835 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | lens table of Example 20 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.52 | mm | 0.0282 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
