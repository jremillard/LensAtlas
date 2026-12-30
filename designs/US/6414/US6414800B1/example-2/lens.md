# Zoom lens for video cameras, 12 elements, 1 to 22.55 mm, f/1.85 to 3.98

- lens: US6414800B1/example-2
- source: US6414800B1
- example: Numerical example 2, in text.md
- type: zoom lens for video cameras
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 22.55
- f_number: 1.85 to 3.98
- half_field_deg: 31.5 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 12 elements and 3 aspheric surfaces. The focal
length is 1 to 22.55 mm at f/1.85 to 3.98, with a half field of 31.5 to 1.55 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.5 | 0.18 | 6.25 | 2.79 | 0.4829678 |
| 2 | 6.08 | not given | not given | 4.78 | 1.65 | 1.17 | 2.092356 |
| 3 | 22.55 | 3.98 | 1.55 | 6.08 | 0.35 | 3.07 | 0.1420049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.297 | 0.38 | 1.84666 / 23.8 | element 1 |
| 2 | 6.682 | 1.52 | 1.603112 / 60.6 | element 2 |
| 3 | -120.232 | 0.05 | air |  |
| 4 | 6.114 | 0.88 | 1.696797 / 55.5 | element 3 |
| 5 | 16.311 | d5 | air |  |
| 6 | 12.864 | 0.2 | 1.834 / 37.2 | element 4 |
| 7 | 1.344 | 0.74 | air |  |
| 8 | -3.873 | 0.2 | 1.81474 / 37 | element 5, asphere |
| 9 | -75 | 0.07 | air |  |
| 10 | 2.319 | 0.7 | 1.84666 / 23.8 | element 6 |
| 11 | -3.711 | 0.04 | air |  |
| 12 | -3.139 | 0.17 | 1.806098 / 40.9 | element 7 |
| 13 | 3.131 | d13 | air |  |
| 14 | infinity | 0.38 | air | stop |
| 15 | 2.489 | 0.85 | 1.583126 / 59.4 | element 8, asphere |
| 16 | 25.305 | 0.1 | air | asphere |
| 17 | 5.216 | 0.2 | 1.84666 / 23.8 | element 9 |
| 18 | 2.738 | 0.33 | air |  |
| 19 | 12.789 | 0.55 | 1.51633 / 64.1 | element 10 |
| 20 | -4.292 | 0.5 | air |  |
| 21 | infinity | d21 | air | fixed stop |
| 22 | 3.06 | 0.7 | 1.51633 / 64.1 | element 11 |
| 23 | -2.829 | 0.17 | 1.84666 / 23.8 | element 12 |
| 24 | -5.411 | 0.75 | air |  |
| 25 | infinity | 0.82 | 1.51633 / 64.2 | glass block |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 2.64239 | 6.73912E-03 | 2.62124E-04 | 3.71477E-03 | 0 |
| 15 | -3.31127 | 2.18668E-02 | -1.38403E-03 | -1.75691E-03 | 1.28774E-03 |
| 16 | 40 | 5.94845E-03 | -1.05613E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.013 | printed | Numerical example 2, in text.md |
| f_2 | focal length | position 2 | 6.08 | mm | 0.013 | printed | Numerical example 2, in text.md |
| f_3 | focal length | position 3 | 22.55 | mm | 0.013 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- **Misprint corrected:** radius of surface 8 from 3.873 to -3.873. As printed, the focal lengths
  are 5.9, 14.2 and 108 instead of 1, 6.08 and 22.55, and the image does not stay in one place.
- **Doubtful values:** the focal length at the long end comes out 1.2 % longer than printed. The
  header prints 1-22.55.
- The table was read by an AI from the text of the patent and traced before it was taken.
