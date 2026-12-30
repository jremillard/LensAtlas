# Wide-angle lens, 17 elements, 17.2 mm, f/4.02

- lens: US7589905B2/example-2
- source: US7589905B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.2
- f_number: 4.02
- half_field_deg: 62.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 17 elements and 2 aspheric surfaces. The focal length is 17.2 mm at
f/4.02, with a half field of 62.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.4116 | 4.5 | 1.78472 / 25.7 | element 1 |
| 2 | 34.9965 | 8.63 | air |  |
| 3 | 46.3673 | 4 | 1.74949 / 35.3 | element 2 |
| 4 | 26.2458 | 10.13 | air |  |
| 5 | 44.517 | 3.5 | 1.58312 / 59.4 | element 3 |
| 6 | 16.1517 | 10.09 | air | asphere |
| 7 | 109.1269 | 9.12 | 1.65411 / 39.7 | element 4 |
| 8 | -35.806 | 2.8 | 1.497 / 81.5 | element 5 |
| 9 | 22.495 | 6.88 | air |  |
| 10 | 24.0261 | 6.99 | 1.65411 / 39.7 | element 6 |
| 11 | -37.837 | 1.8 | 1.60311 / 60.6 | element 7 |
| 12 | 14.9686 | 1.88 | air |  |
| 13 | 23.1685 | 4.84 | 1.62588 / 35.7 | element 8 |
| 14 | -56.8406 | 0.63 | air |  |
| 15 | -28.8248 | 1.2 | 1.834 / 37.2 | element 9 |
| 16 | 1501.6599 | 0.2 | air |  |
| 17 | 33.932 | 3.77 | 1.51742 / 52.4 | element 10 |
| 18 | -24.8489 | 2.88 | air |  |
| 19 | infinity | 2.07 | air | stop |
| 20 | -50.9991 | 1 | 1.834 / 37.2 | element 11 |
| 21 | 33.8538 | 0.15 | air |  |
| 22 | 17.6293 | 2.91 | 1.5927 / 35.3 | element 12 |
| 23 | -92.1092 | 0.2 | air |  |
| 24 | 35.1209 | 1 | 1.834 / 37.2 | element 13 |
| 25 | 11.0695 | 5.79 | 1.497 / 81.5 | element 14 |
| 26 | -25.4903 | 4.43 | air |  |
| 27 | -14.9581 | 1.2 | 1.834 / 37.2 | element 15 |
| 28 | -119.6868 | 0.15 | air |  |
| 29 | 145.0957 | 8.92 | 1.497 / 81.5 | element 16 |
| 30 | -17.5215 | 0.15 | air |  |
| 31 | -56.4604 | 5 | 1.58312 / 59.4 | element 17 |
| 32 | -27.6583 | 50.092946 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.03337 | -3.0161E-06 | -1.75946E-10 | 2.83614E-12 | -2.07198E-14 |
| 32 | 0 | 1.378E-05 | 1.89914E-08 | -3.65199E-12 | 3.56919E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.2 | mm | 0.0688 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 62.9 deg | 32.64 | mm | 0.653 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
