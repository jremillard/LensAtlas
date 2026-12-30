# Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44

- lens: US5631780A/table-5
- source: US5631780A
- example: Table 5 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.7009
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

| position | magnification | object distance | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|---|
| 1 | not given | infinity | 1.44 | 42 | 3.7539 | 37.8953 |
| 2 | -0.0336 | 716.8762 | 1.44 | 42 | 2.9035 | 38.753 |
| 3 | -0.1294 | 174.8345 | 1.44 | 42 | 0.516 | 41.2381 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4425 | 2 | 1.77279 / 49.45 | element 1 |
| 2 | 24.8438 | 9 | air |  |
| 3 | 58.3318 | 4 | 1.80384 / 33.89 | element 2 |
| 4 | 143.0601 | d4 | air |  |
| 5 | 45.9683 | 1.7 | 1.6935 / 53.75 | element 3 |
| 6 | 18.7862 | 7.6382 | air | asphere |
| 7 | 35.0831 | 14 | 1.5168 / 64.1 | element 4 |
| 8 | 24.1314 | 9.2 | 1.84042 / 43.35 | element 5 |
| 9 | -86.9583 | 0.1 | air |  |
| 10 | 228.8726 | 1.5 | 1.4645 / 65.77 | element 6 |
| 11 | 45.2843 | 11.25 | air |  |
| 12 | -17.9486 | 1.5 | 1.86074 / 23.01 | element 7 |
| 13 | 92.0102 | 4.7 | 1.79631 / 40.9 | element 8 |
| 14 | -36.499 | 0.1 | air | asphere |
| 15 | -341.2686 | 6 | 1.7481 / 52.3 | element 9 |
| 16 | -28.5847 | 0.05 | air |  |
| 17 | -68.7799 | 5 | 1.713 / 53.93 | element 10 |
| 18 | -28.1497 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.0556 | -9.09E-06 | -7.0915E-08 | 2.2572E-10 | -1.0047E-12 |
| 14 | 2.5739 | 2.396E-05 | 4.4206E-08 | -5.2696E-11 | 1.3795E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7009 | mm | 0.03 | printed | Table 5 in text.md |
| magnification_2 | magnification | position 2 | -0.0336 |  | 0.0003 | printed | Table 5 in text.md |
| magnification_3 | magnification | position 3 | -0.1294 |  | 0.0003 | printed | Table 5 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 37.8953 | mm | 0.01 | printed | Table 5 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 38.753 | mm | 0.01 | printed | Table 5 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 41.2381 | mm | 0.01 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 3 are near settings, for objects at 716.9 and 174.8 mm in front of surface 1: the
  printed magnifications follow. The front group moves against the rest for focusing.
- The k of the patent is 1 + K: with K = k - 1 the light on the axis is sharp, with K = k it is not.
- The patent places the diaphragm in the wide space in the middle of the second group and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
