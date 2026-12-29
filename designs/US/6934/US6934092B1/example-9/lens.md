# Zoom lens, 5 elements, 1 to 1.93 mm, f/3.5 to 4.31

- lens: US6934092B1/example-9
- source: US6934092B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.93
- f_number: 3.5 to 4.31
- half_field_deg: 26.95 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 5 elements and 2 aspheric surfaces. The focal length is 1 to 1.93 mm at f/3.5 to
4.31, with a half field of 26.95 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 26.95 | 3.32 | 0.47 | 0.42 | 0.662536 |
| 2 | 1.47 | not given | not given | 1.46 | 0.17 | 0.61 | 0.670771 |
| 3 | 1.93 | 4.31 | 14.75 | 0.43 | 0.07 | 0.81 | 0.670603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.066 | 0.31 | 1.834 / 87.2 | element 1 |
| 2 | -13.666 | 0.06 | air |  |
| 3 | 5.337 | 0.21 | 1.84668 / 23.8 | element 2 |
| 4 | 2.606 | 0.24 | air |  |
| 5 | 2.465 | 0.17 | 1.719995 / 50.2 | element 3 |
| 6 | 1.075 | 0.66 | air |  |
| 7 | 1.265 | 0.31 | 1.834 / 37.2 | element 4 |
| 8 | 1.505 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 0.874 | 1.04 | 1.455999 / 90.3 | element 5, asphere |
| 11 | -4.633 | d11 | air | asphere |
| 12 | infinity | 0.64 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.31928 | 9.51923E-03 | -2.43528E-02 | 7.43365E-02 | -1.37594E+00 |
| 11 | 17.7845 | 4.24155E-01 | 2.71348E-02 | -4.58833E-04 | -2.37309E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 1.47 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 1.93 | mm | 0.00772 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 87.2 for the Abbe number of element 1. It is probably a misprint for 37.2, the
  value of element 4 with the same index. The number is kept as printed.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.46353). The
  patent means something else, or the number was misread.
