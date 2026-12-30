# Zoom lens, 8 elements, 1 to 2.773 mm, f/3.61 to 5.67

- lens: US5661606A/embodiment-1
- source: US5661606A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.773
- f_number: 3.61 to 5.67
- half_field_deg: 36.05 to 14.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio and including two
lens units". It has 8 elements and one aspheric surface. The focal length is 1 to 2.773 mm at f/3.61
to 5.67, with a half field of 36.05 to 14.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.61 | 36.05 | 1.4747 | 0 | 1.56968 |
| 2 | 2.0243 | not given | not given | 0.3334 | 0.2148 | 2.214735 |
| 3 | 2.7733 | 5.67 | 14.05 | 0.0325 | 0.3719 | 2.686564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3395 | 0.0648 | 1.79631 / 40.9 | element 1 |
| 2 | 0.8014 | 0.2227 | air |  |
| 3 | 3.724 | 0.0012 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 2.4357 | 0.0648 | 1.77279 / 49.5 | element 3 |
| 5 | 1.0595 | 0.168 | air |  |
| 6 | 1.1807 | 0.1457 | 1.80458 / 25.5 | element 4 |
| 7 | 3.3328 | d7 | air |  |
| 8 | 0.8342 | 0.1457 | 1.58913 / 61.1 | element 5 |
| 9 | -11.7341 | 0.0648 | air |  |
| 10 | infinity | 0.0162 | air | stop |
| 11 | 0.7653 | 0.1134 | 1.51823 / 58.9 | element 6 |
| 12 | 3.4769 | 0.0405 | air |  |
| 13 | -2.7268 | 0.2389 | 1.79504 / 28.6 | element 7 |
| 14 | 0.6045 | 0.0445 | air |  |
| 15 | 1.3878 | 0.1498 | 1.60342 / 38 | element 8 |
| 16 | -1.3877 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.09922E-01 | 8.42904E-02 | 1.15588E-01 | 1.5307E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 2.0243 | mm | 0.0081 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 2.7733 | mm | 0.0111 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.5695 | mm | 0.00628 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.214 | mm | 0.00886 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.6852 | mm | 0.0107 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: surface 17 is a flare stop.
