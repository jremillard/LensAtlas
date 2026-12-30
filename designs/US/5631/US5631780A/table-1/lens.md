# Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44

- lens: US5631780A/table-1
- source: US5631780A
- example: Table 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.701
- f_number: 1.44
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Nikon with a long back focus, for reflex cameras. The focal length is
24.7 mm at f/1.44, with a half field of 42 degrees. It has 10 elements and two aspheric surfaces.
Its two front lenses stay behind when the rest moves forward for near objects. The table gives the
settings for a distant object and for two near ones.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | F-number | half field (deg) | d4 | d19 |
|---|---|---|---|---|---|---|
| 1 | not given | infinity | 1.44 | 42 | 4.1653 | 38.0559 |
| 2 | -0.0336 | 716.7127 | 1.44 | 42 | 3.3181 | 38.9094 |
| 3 | -0.1313 | 171.1088 | 1.44 | 42 | 0.8825 | 41.4333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8892 | 2 | 1.79668 / 45.37 | element 1 |
| 2 | 26.4283 | 9.8 | air |  |
| 3 | 78.2844 | 4 | 1.79504 / 28.56 | element 2 |
| 4 | 316.8005 | d4 | air |  |
| 5 | 42.5003 | 1.7 | 1.65844 / 50.84 | element 3 |
| 6 | 18.365 | 8.65 | air | asphere |
| 7 | 84.3933 | 12.5 | 1.5168 / 64.1 | element 4 |
| 8 | 150.762 | 0.1 | air |  |
| 9 | 32.5889 | 10 | 1.84042 / 43.35 | element 5 |
| 10 | -61.7517 | 0.1 | air |  |
| 11 | 429.1414 | 1.5 | 1.4645 / 65.77 | element 6 |
| 12 | 30.678 | 11.75 | air |  |
| 13 | -17.7566 | 1.5 | 1.86074 / 23.01 | element 7 |
| 14 | 61.7448 | 5.5 | 1.80454 / 39.61 | element 8 |
| 15 | -36.7975 | 0.1 | air | asphere |
| 16 | -1632.152 | 6.5 | 1.77279 / 49.45 | element 9 |
| 17 | -29.09 | 0.1 | air |  |
| 18 | -51.6118 | 4.2 | 1.713 / 53.93 | element 10 |
| 19 | -28.57 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.3 | -1.727E-06 | 3.0052E-09 | -5.5613E-11 | 4.2494E-14 |
| 15 | 1 | 2.0226E-05 | 2.4437E-08 | 1.5914E-11 | -1.002E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.701 | mm | 0.03 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.0336 |  | 0.0003 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -0.1313 |  | 0.0003 | printed | Table 1 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 38.0559 | mm | 0.01 | printed | Table 1 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 38.9094 | mm | 0.01 | printed | Table 1 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 41.4333 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 3 are near settings, for objects at 716.7 and 171.1 mm in front of surface 1: the
  printed magnifications follow. The front group moves against the rest for focusing.
- The k of the patent is 1 + K: with K = k - 1 the light on the axis is sharp, with K = k it is not.
- The patent places the diaphragm in the wide space in the middle of the second group and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
