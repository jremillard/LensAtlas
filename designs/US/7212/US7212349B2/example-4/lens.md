# Zoom lens, 7 elements, 7.73 to 21.8 mm, f/2.87 to 5.06

- lens: US7212349B2/example-4
- source: US7212349B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 21.8
- f_number: 2.87 to 5.06
- half_field_deg: 32.9 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.73 to 21.8 mm at f/2.87 to 5.06, with a half field of 32.9
to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.87 | 32.9 | 19.1499 | 6.0242 | 1.00147 |
| 2 | 14 | 3.84 | 18.7 | 8.1962 | 12.6936 | 1.001754 |
| 3 | 21.8 | 5.06 | 12.2 | 3.3644 | 20.9905 | 1.002233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.8129 | 1.5 | 1.77377 / 47.18 | element 1 |
| 2 | 6.5064 | 2.5 | air | asphere |
| 3 | 11.6258 | 2.2 | 1.80518 / 25.43 | element 2 |
| 4 | 31.2859 | d4 | air |  |
| 5 | infinity | 0.4 | air |  |
| 6 | 9.9886 | 2.2 | 1.48749 / 70.23 | element 3, stop, asphere |
| 7 | -31.8556 | 0.1 | air | asphere |
| 8 | 7.1455 | 2.6 | 1.6968 / 55.52 | element 4 |
| 9 | -23.7572 | 0.9 | 1.720467 / 34.71 | element 5 |
| 10 | 4.724 | 1 | air |  |
| 11 | 51.7854 | 1.3 | 1.49782 / 82.52 | element 6 |
| 12 | -42.6455 | d12 | air |  |
| 13 | 33.0418 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | -33.0418 | 3.8 | air |  |
| 15 | infinity | 2 | 1.54437 / 70.51 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2976 | -1.5103E-04 | -1.7508E-06 | -2.8264E-08 | -1.407E-09 |
| 6 | 0 | -1.1878E-04 | -2.4764E-06 | -8.6288E-08 | -1.407E-09 |
| 7 | 34 | 1.4843E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.8 | mm | 0.0872 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
