# Camera lens, 12 elements, 100 mm, f/2

- lens: US4934797A/example-4
- source: US4934797A
- example: Example 4, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.1
- magnification: -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system of a
retrofocus type". It has 12 elements and one aspheric surface. The focal length is 100 mm at f/2,
with a half field of 42.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.3 behind surface 10, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 2 | 42.1 | infinity | 0 | 15.87 | 153.122414 |
| 2 | not given | not given | not given | 970.853618 | -0.1 | 4.95 | 164.049869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1039.279 | 12.51 | 1.72916 / 54.7 | element 1 |
| 2 | 7744.716 | 0.41 | air |  |
| 3 | 272.341 | 7.13 | 1.834 / 37.2 | element 2 |
| 4 | 92.782 | 29.31 | air |  |
| 5 | 731.794 | 12.84 | 1.7618 / 27.1 | element 3 |
| 6 | -596.986 | d6 | air |  |
| 7 | 312.76 | 5.3 | 1.72916 / 54.7 | element 4 |
| 8 | 83.319 | 37.82 | air |  |
| 9 | 128.385 | 36.69 | 1.80518 / 25.4 | element 5 |
| 10 | -459.874 | 10.6 | air |  |
| 11 | -528.398 | 6.52 | 1.74 / 28.3 | element 6 |
| 12 | 64.793 | 35.67 | 1.8044 / 39.6 | element 7 |
| 13 | -126.675 | 11.8 | air |  |
| 14 | -114.137 | 1.22 | 1.5201 / 50.8 | element 8, asphere |
| 15 | -88.794 | 7.34 | 1.78472 / 25.7 | element 9 |
| 16 | 223.786 | 10.72 | air |  |
| 17 | -288.491 | 6.11 | 1.80518 / 25.4 | element 10 |
| 18 | -1508.807 | 20.48 | 1.7725 / 49.6 | element 11 |
| 19 | -108.715 | 0.41 | air |  |
| 20 | -299.707 | 19.22 | 1.618 / 63.4 | element 12 |
| 21 | -95.521 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -7.869E-07 | -5.331E-11 | 1.765E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 153.12 | mm | 0.612 | printed | lens table of Example 4 in text.md |
| m_2 | magnification, object at the given distance | position 2 | -0.1 |  | 0.05 | printed | lens table of Example 4 in text.md |
| bf_2 | image distance from the last surface of the table | position 2 | 164.04 | mm | 0.656 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2 is the near setting at 1/10, with the printed space and image distance. The near object
  distance is not printed. It is calculated from the printed magnification.
- Stop: the text says that the stop lies between the positive lens and the cemented lens of the rear
  group, without a distance.
