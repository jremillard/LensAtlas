# Zoom lens, 7 elements, 7.72 to 25.5 mm, f/2.89 to 5.62

- lens: US7212349B2/example-2
- source: US7212349B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 25.5
- f_number: 2.89 to 5.62
- half_field_deg: 32.9 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 7.72 to 25.5 mm at f/2.89 to 5.62, with a half field of 32.9
to 10.5 degrees. The table gives 3 positions.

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
| 1 | 7.72 | 2.89 | 32.9 | 18.8461 | 6.1501 | 0.998569 |
| 2 | 14 | 3.84 | 18.8 | 7.9006 | 12.8069 | 0.998468 |
| 3 | 25.5 | 5.62 | 10.5 | 1.8325 | 24.9968 | 0.998316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 1.3 | 1.7725 / 49.61 | element 1 |
| 2 | 6.0701 | 2 | air | asphere |
| 3 | 10.3134 | 2.2 | 1.79504 / 28.56 | element 2 |
| 4 | 32.0656 | d4 | air |  |
| 5 | infinity | 0.4 | air |  |
| 6 | 7.1381 | 2.2 | 1.49782 / 82.52 | element 3, stop |
| 7 | -72.5371 | 0.1 | air |  |
| 8 | 10.8934 | 2.6 | 1.6935 / 53.22 | element 4, asphere |
| 9 | -6.8548 | 0.8 | 1.654115 / 39.68 | element 5 |
| 10 | 5.3379 | 0.95 | air |  |
| 11 | 1831.2738 | 1.3 | 1.49782 / 82.52 | element 6 |
| 12 | -25.0522 | d12 | air |  |
| 13 | 31.9868 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | -31.9868 | 3.8 | air |  |
| 15 | infinity | 2 | 1.54437 / 70.51 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2152 | -2.2326E-04 | -4.8222E-06 | 4.4956E-08 | -4.4353E-09 |
| 8 | -1.7578 | -1.8167E-04 | -8.7529E-06 | -3.202E-08 | -5.1852E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 25.5 | mm | 0.102 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
