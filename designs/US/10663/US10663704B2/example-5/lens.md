# Zoom lens, 12 elements, 18.5 to 53.29 mm, f/3.27 to 4.65

- lens: US10663704B2/example-5
- source: US10663704B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.29
- f_number: 3.27 to 4.65
- half_field_deg: 41.98 to 15.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and one aspheric surface. The focal length is 18.5
to 53.29 mm at f/3.27 to 4.65, with a half field of 41.98 to 15.03 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.27 | 41.98 | 0.2 | 2.68588 | 13.05009 | 19.363077 |
| 2 | 29.99 | 4.24 | 26.95 | 0.53995 | 2.97437 | 4.25341 | 32.551371 |
| 3 | 53.29 | 4.65 | 15.03 | 18.55691 | 4.4869 | 0.2 | 38.063892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.6089 | 0.8 | 1.846663 / 56.06 | element 1 |
| 2 | 26.7076 | 8.7676 | 1.804199 / 27.04 | element 2 |
| 3 | 168.7089 | d3 | air |  |
| 4 | 60.1788 | 0.8 | 1.903658 / 41.64 | element 3 |
| 5 | 13.1274 | 6.8449 | air |  |
| 6 | -40.4915 | 0.8 | 1.739905 / 23.57 | element 4 |
| 7 | 22.2763 | 0.2 | air |  |
| 8 | 20.5255 | 3.7229 | 1.92286 / 64.97 | element 5 |
| 9 | -63.7521 | d9 | air |  |
| 10 | -21.857 | 0.8 | 1.806099 / 38.96 | element 6 |
| 11 | -58.888 | d11 | air |  |
| 12 | 2824.2386 | 1.3308 | 1.804199 / 27.04 | element 7 |
| 13 | -46.2898 | 0.2 | air |  |
| 14 | 19.5419 | 2.8008 | 1.785897 / 28.71 | element 8 |
| 15 | -21.4622 | 0.8 | 1.846663 / 56.06 | element 9 |
| 16 | 88.8419 | 1.0643 | air |  |
| 17 | infinity | 13.9355 | air | stop |
| 18 | -164.5357 | 5.8435 | 1.487496 / 17.31 | element 10, asphere |
| 19 | -10.4013 | 0.8 | 1.7589 / 33.08 | element 11 |
| 20 | -44.2438 | 0.2 | air |  |
| 21 | 42.0115 | 2.6551 | 1.890489 / 33.02 | element 12 |
| 22 | -765.8628 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -3.13683E-05 | -3.13787E-08 | -1.62732E-09 | 3.6935E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.36 | mm | 0.0774 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.98 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.55 | mm | 0.13 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 53.29 | mm | 0.213 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.06 | mm | 0.152 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
