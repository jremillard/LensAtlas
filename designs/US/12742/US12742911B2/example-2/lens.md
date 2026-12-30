# Camera lens, 7 elements, 33.53 mm, f/1.3

- lens: US12742911B2/example-2
- source: US12742911B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.53
- f_number: 1.3
- half_field_deg: 32.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 33.53
mm at f/1.3, with a half field of 32.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.075 | 2.7 | 1.65412 / 39.7 | element 1 |
| 2 | 113.073 | 1.07 | air |  |
| 3 | 36.667 | 9.04 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -47.289 | 6.97 | air | asphere |
| 5 | infinity | -0.44 | air | stop |
| 6 | 44.314 | 7.13 | 1.7725 / 49.6 | element 3 |
| 7 | -43.91 | 1.24 | 1.95906 / 17.5 | element 4 |
| 8 | 50.551 | 3.25 | air |  |
| 9 | 986.796 | 1.33 | 1.51742 / 52.4 | element 5 |
| 10 | 30.657 | 10.58 | 1.95375 / 32.3 | element 6 |
| 11 | -91.045 | 12.06 | air |  |
| 12 | -35.618 | 3.25 | 1.5311 / 55.9 | element 7, asphere |
| 13 | 62.751 | 2.14 | air | asphere |
| 14 | infinity | 1.35 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -6.83768E-06 | -5.74184E-09 | 1.37624E-11 | 0 | 0 |
| 4 | 0 | 3.56356E-06 | -8.14309E-09 | 1.8014E-11 | 0 | 0 |
| 12 | 0 | -1.77536E-04 | 7.5291E-07 | -2.20433E-09 | 3.38511E-12 | -1.40735E-15 |
| 13 | 0 | -1.29198E-04 | 4.72083E-07 | -9.75986E-10 | 1.04486E-12 | -4.30655E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.53 | mm | 0.134 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.0168 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Half of the picture diagonal: 21.64 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the term A8 of surface 13 as 9.75986E-10, without a minus sign. With it, rays at
  more than 20 degrees miss surfaces; with the minus sign the picture is sharp up to the edge, and
  the signs change from term to term as on surface 12. The minus sign is added here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
