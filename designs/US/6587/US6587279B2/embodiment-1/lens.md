# Zoom projection lens, 10 elements, 28 to 33.6 mm, f/2 to 2.3

- lens: US6587279B2/embodiment-1
- source: US6587279B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 28 to 33.6
- f_number: 2 to 2.3
- half_field_deg: not given
- magnification: -0.01161 to -0.01393
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector". It has 10 elements and one aspheric surface. The focal length is 28 to 33.6 mm at f/2 to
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

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d7 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 2 | not given | 2400 | -0.01161 | 14.83 | 8.02 | 3.69 | 0.8 | 6.184252 |
| 2 | 31.04 | not given | not given | 2400 | -0.01285 | 12.12 | 4.86 | 7.05 | 3.3 | 6.129035 |
| 3 | 33.6 | 2.3 | not given | 2400 | -0.01393 | 10.23 | 1.81 | 9.88 | 5.42 | 6.037048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.5 | 1.5 | 1.48749 / 70.4 | element 1 |
| 2 | 17.32 | d2 | air | asphere |
| 3 | 27.27 | 4.05 | 1.71736 / 29.5 | element 2 |
| 4 | 652.44 | d4 | air |  |
| 5 | 46.75 | 4.2 | 1.72342 / 38 | element 3 |
| 6 | -34.68 | 1.3 | 1.74077 / 27.8 | element 4 |
| 7 | 200.04 | d7 | air |  |
| 8 | 22.72 | 3 | 1.497 / 81.6 | element 5 |
| 9 | 172.92 | 1.3 | 1.74077 / 27.8 | element 6 |
| 10 | 21.3 | 4.2 | air |  |
| 11 | -14.19 | 1.2 | 1.84666 / 23.8 | element 7 |
| 12 | 52.11 | 7.2 | 1.497 / 81.6 | element 8 |
| 13 | -18.36 | 0.2 | air |  |
| 14 | -373.88 | 4.45 | 1.835 / 43 | element 9 |
| 15 | -34.22 | d15 | air |  |
| 16 | 66.55 | 4.85 | 1.80518 / 25.5 | element 10 |
| 17 | -101.05 | 5 | air |  |
| 18 | infinity | 30 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.32099E-05 | -5.23408E-08 | 1.18988E-10 | -9.11028E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 31.04 | mm | 0.124 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 33.6 | mm | 0.134 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The distances of the table are for a picture 2.4 m in front of the lens. The object distance is
  this 2.4 m, counted from surface 1. The magnifications are calculated. The focal lengths follow
  from the same distances.
