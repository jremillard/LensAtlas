# Zoom projection lens, 9 elements, 28 to 33.6 mm, f/2 to 2.3

- lens: US6587279B2/lens-table-1
- source: US6587279B2
- example: Lens table 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 28 to 33.6
- f_number: 2 to 2.3
- half_field_deg: not given
- magnification: -0.01159 to -0.0139
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector". It has 9 elements and one aspheric surface. The focal length is 28 to 33.6 mm at f/2 to
2.3. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d7 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 2 | not given | 2400 | -0.01159 | 10.92 | 7.78 | 7.27 | 0.6 | 7.541033 |
| 2 | 30.76 | not given | not given | 2400 | -0.01273 | 8.74 | 5.02 | 10.53 | 2.28 | 7.540025 |
| 3 | 33.6 | 2.3 | not given | 2400 | -0.0139 | 6.98 | 1.81 | 13.77 | 4 | 7.468365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.54 | 1.4 | 1.48749 / 70.4 | element 1 |
| 2 | 16.18 | d2 | air | asphere |
| 3 | 22.67 | 4.1 | 1.64769 / 33.8 | element 2 |
| 4 | 240.05 | d4 | air |  |
| 5 | 38.88 | 3.42 | 1.67003 / 47.2 | element 3 |
| 6 | -54.53 | 1.2 | 1.84666 / 23.8 | element 4 |
| 7 | 1271.34 | d7 | air |  |
| 8 | 28.25 | 1.5 | 1.53172 / 48.8 | element 5 |
| 9 | 19.2 | 4 | air |  |
| 10 | -12 | 1.74 | 1.84666 / 23.8 | element 6 |
| 11 | 88.16 | 6.9 | 1.497 / 81.6 | element 7 |
| 12 | -17.85 | 0.2 | air |  |
| 13 | -143.17 | 4.47 | 1.834 / 37.3 | element 8 |
| 14 | -29.84 | d14 | air |  |
| 15 | 76.62 | 5.04 | 1.835 / 43 | element 9 |
| 16 | -70.92 | 5.29 | air |  |
| 17 | infinity | 29.2 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.458E-05 | -5.5807E-08 | 6.15709E-11 | -1.19603E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 30.76 | mm | 0.123 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 33.6 | mm | 0.134 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The distances of the table are for a picture 2.4 m in front of the lens. The object distance is
  this 2.4 m, counted from surface 1. The magnifications are calculated. The focal lengths follow
  from the same distances.
