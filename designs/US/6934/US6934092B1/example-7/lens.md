# Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.33

- lens: US6934092B1/example-7
- source: US6934092B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.97
- f_number: 2.85 to 5.33
- half_field_deg: 33.05 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 7 elements and one aspheric surface. The focal length is 1 to 2.97 mm at f/2.85 to
5.33, with a half field of 33.05 to 12.35 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 33.05 | 2.7 | 1.99 | 0.53 | 1.098881 |
| 2 | 2.53 | not given | not given | 0.48 | 0.57 | 1.86 | 1.090709 |
| 3 | 2.97 | 5.33 | 12.35 | 0.42 | 0.28 | 2.24 | 1.087824 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.194 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | -12.262 | 0.08 | air |  |
| 3 | 10.325 | 0.27 | 1.772499 / 49.6 | element 2 |
| 4 | 1.805 | 0.31 | air |  |
| 5 | 3.038 | 0.21 | 1.693501 / 53.2 | element 3 |
| 6 | 1.325 | 0.46 | air |  |
| 7 | 1.517 | 0.4 | 1.698947 / 30.1 | element 4 |
| 8 | 2.208 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 1.334 | 0.64 | 1.583126 / 59.4 | element 5, asphere |
| 11 | -4.412 | 0.08 | air |  |
| 12 | 8.019 | 0.32 | 1.84666 / 23.8 | element 6 |
| 13 | 1.314 | 0.14 | air |  |
| 14 | 4.223 | 0.4 | 1.834 / 37.2 | element 7 |
| 15 | -4.136 | d15 | air |  |
| 16 | infinity | 0.82 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.145983 | -6.79192E-02 | -2.53234E-02 | -2.73981E-03 | -3.31441E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 2.53 | mm | 0.0101 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 2.97 | mm | 0.0119 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
