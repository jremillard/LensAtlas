# Telephoto lens, 10 elements, 105.025 mm, f/1.45

- lens: US10302905B2/example-4
- source: US10302905B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105.025
- f_number: 1.45
- half_field_deg: 11.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, image-capturing device
comprising optical system and method for manufacturing optical system". It has 10 elements and one
aspheric surface. The focal length is 105.025 mm at f/1.45, with a half field of 11.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.1262 | 10 | 1.618 / 63.34 | element 1 |
| 2 | 125.8931 | 0.1 | air |  |
| 3 | 66.3693 | 12 | 1.433852 / 95.25 | element 2 |
| 4 | 519.0687 | 0.1 | air |  |
| 5 | 55.6397 | 7 | 1.433852 / 95.25 | element 3 |
| 6 | 64.6481 | 6.2 | air |  |
| 7 | 10767.5395 | 3 | 1.57501 / 41.51 | element 4 |
| 8 | 39.8759 | 17.5667 | air | asphere |
| 9 | 50.7155 | 5 | 1.49782 / 82.57 | element 5 |
| 10 | 150.0671 | 5.8796 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 39.7132 | 6 | 1.755 / 52.34 | element 6 |
| 13 | 153.9829 | 3.8107 | air |  |
| 14 | -202.5206 | 1.4 | 1.60342 / 38.03 | element 7 |
| 15 | 26.1649 | 5.4 | air |  |
| 16 | -508.7617 | 5 | 1.49782 / 82.57 | element 8 |
| 17 | -44.2478 | 4 | air |  |
| 18 | -28.0474 | 1.6 | 1.58144 / 40.98 | element 9 |
| 19 | 52.2303 | 7.5 | 1.883 / 40.66 | element 10 |
| 20 | -41.8041 | 36.40494 | air |  |
| 21 | infinity | 2 | 1.5168 / 63.88 |  |
| 22 | infinity | 0.68846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -0.19 | 4.80154E-07 | 5.46322E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105.025 | mm | 0.42 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.412 | mm | 0.154 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 20 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
