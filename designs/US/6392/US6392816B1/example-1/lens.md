# Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.58

- lens: US6392816B1/example-1
- source: US6392816B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.63
- f_number: 2.88 to 3.58
- half_field_deg: 30.9 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system and
optical apparatus having the same". It has 15 elements and 2 aspheric surfaces. The focal length is
1 to 9.63 mm at f/2.88 to 3.58, with a half field of 30.9 to 3.55 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 30.9 | 0.16 | 4.68 | 0.37 | 1.35 | 0.868656 |
| 2 | 5.1 | not given | not given | 3.58 | 1.27 | 1.11 | 0.62 | 0.860311 |
| 3 | 9.63 | 3.58 | 3.55 | 4.54 | 0.31 | 0.77 | 0.96 | 0.868457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.913 | 0.25 | 1.84666 / 23.8 | element 1 |
| 2 | 5.607 | 0.97 | 1.48749 / 70.2 | element 2 |
| 3 | -35.345 | 0.04 | air |  |
| 4 | 4.785 | 0.54 | 1.696797 / 55.5 | element 3 |
| 5 | 13.699 | d5 | air |  |
| 6 | 11.253 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.258 | 0.65 | air |  |
| 8 | -6.098 | 0.12 | 1.696797 / 55.5 | element 5 |
| 9 | 10.37 | 0.09 | air |  |
| 10 | 2.051 | 0.54 | 1.84666 / 23.8 | element 6 |
| 11 | -30.428 | 0.12 | 1.834 / 37.2 | element 7 |
| 12 | 2.987 | d12 | air |  |
| 13 | infinity | 0.48 | air | stop |
| 14 | 5.055 | 0.36 | 1.696797 / 55.5 | element 8 |
| 15 | -3.928 | 0.11 | air |  |
| 16 | 4.309 | 0.39 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -2.039 | 0.11 | 1.84666 / 23.8 | element 10 |
| 18 | -7.34 | d18 | air |  |
| 19 | -2.587 | 0.34 | 1.805181 / 25.4 | element 11 |
| 20 | -1.496 | 0.12 | 1.603112 / 60.6 | element 12 |
| 21 | 3.421 | d21 | air |  |
| 22 | 3.28 | 0.52 | 1.58313 / 59.4 | element 13 |
| 23 | -2.031 | 0.04 | air | asphere |
| 24 | 15.237 | 0.45 | 1.603112 / 60.6 | element 14 |
| 25 | -2.694 | 0.11 | 1.84666 / 23.8 | element 15 |
| 26 | 10.88 | 0.54 | air |  |
| 27 | infinity | 0.54 | 1.51633 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.301997 | -2.1167E-04 | -4.22193E-04 | 0 |
| 23 | -1.74744 | 1.42518E-02 | -1.3884E-03 | -1.11439E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 9.63 | mm | 0.0385 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.58934). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 23 is printed as 2.031 and taken as -2.031. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
