# Telephoto lens, 2 elements, 25.61 mm, f/5.12

- lens: US11438493B2/example-1
- source: US11438493B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.61
- f_number: 5.12
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical apparatus and imaging system
having the same". It has 2 elements and one aspheric surface. The focal length is 25.61 mm at
f/5.12, with a half field of 10 degrees.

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
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.061 | 9.68 | 1.51633 / 64.1 | element 1, asphere |
| 2 | -5.112 | 0.99 | air |  |
| 3 | -4.179 | 4.55 | 1.854 / 40.4 | element 2 |
| 4 | -30.577 | 10.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.44241E-04 | -2.41737E-06 | -4.06133E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.61 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10.26 | mm | 0.041 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 10.2092). The
  patent means something else, or the number was misread.
- One lens of an array: the other lenses of the same example, AB(2, 2) with a focal length of 16.29
  and AB(1, 2) with 19.99, are not in this file.
- Stop: the text has only a field stop in the intermediate image of the objective in front.
