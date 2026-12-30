# Telephoto lens, 13 elements, 102.643 mm, f/1.44

- lens: US11150385B2/example-2
- source: US11150385B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.643
- f_number: 1.44
- half_field_deg: 11.92
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical device comprising
optical system, and method for manufacturing optical system". It has 13 elements and one aspheric
surface. The focal length is 102.643 mm at f/1.44, with a half field of 11.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.918 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.7446 | 5.46 | 1.59349 / 67 | element 1 |
| 2 | -941.7204 | 0.1 | air |  |
| 3 | 99.9598 | 9.402 | 1.49782 / 82.57 | element 2 |
| 4 | -635.5941 | 0.1 | air |  |
| 5 | 67.8117 | 13.106 | 1.49782 / 82.57 | element 3 |
| 6 | -170.8316 | 3.5 | 1.64769 / 33.72 | element 4 |
| 7 | 136.6574 | 8.654 | air |  |
| 8 | -132.4272 | 4.4 | 1.80809 / 22.74 | element 5 |
| 9 | -82.8793 | 2.5 | 1.48749 / 70.32 | element 6 |
| 10 | 43.9005 | 16.649 | air |  |
| 11 | 76.6763 | 6.7 | 1.74397 / 44.85 | element 7 |
| 12 | -145.7505 | 0.1 | air |  |
| 13 | 365.2993 | 1.8 | 1.51742 / 52.2 | element 8 |
| 14 | 35.1561 | 7.5 | air |  |
| 15 | infinity | 5.022 | air | stop |
| 16 | -52.4116 | 1.8 | 1.60482 / 34.33 | element 9 |
| 17 | 48.3217 | 8.5 | 1.76457 / 48.44 | element 10 |
| 18 | -99.2231 | 0.1 | air |  |
| 19 | 302.9147 | 7 | 1.72916 / 54.61 | element 11 |
| 20 | -46.5754 | 1.8 | 1.61532 / 33.18 | element 12 |
| 21 | 63.2075 | 2 | air |  |
| 22 | 63.5028 | 6 | 1.90265 / 35.72 | element 13 |
| 23 | -264.5316 | 44.624536 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.199E-07 | -4.073E-11 | -2.713E-13 | 4.702E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.643 | mm | 0.411 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.626 | mm | 0.179 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
