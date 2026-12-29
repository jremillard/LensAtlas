# Zoom lens, 2 elements, 39.3 to 68.2 mm, f/11

- lens: US5327290A/example-15
- source: US5327290A
- example: Example 15, in text.md
- type: zoom lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 68.2
- f_number: 11
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 2 elements and 4 aspheric surfaces. The focal length is 39.3 to 68.2 mm at f/11. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 39.3 | 11 | not given | 22.269 | 11.355173 |
| 2 | 51.8 | 11 | not given | 10.239 | 35.987938 |
| 3 | 68.2 | 11 | not given | 1.103 | 68.411519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.353 | 9.127 | 1.4914 / 57.82 | element 1, asphere |
| 2 | -11.768 | d2 | air | asphere |
| 3 | -31.942 | 5.642 | 1.584 / 31 | element 2, asphere |
| 4 | -275.664 | d4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5773 | -1.4641E-04 | -9.2491E-07 | -5.9986E-08 | 6.4032E-10 | 6.3058E-12 |
| 2 | 0.4823 | 3.8426E-05 | -4.0152E-07 | -2.7019E-09 | 1.4298E-11 | 1.9323E-12 |
| 3 | 2.0209 | 3.535E-05 | -4.0566E-07 | 3.0804E-09 | -4.3954E-11 | 1.9676E-13 |
| 4 | 5.9226 | 1.0607E-05 | 1.7452E-07 | -3.0688E-09 | 1.0826E-11 | -8.7607E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 51.8 | mm | 0.207 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
