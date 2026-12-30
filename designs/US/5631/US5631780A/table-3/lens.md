# Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.42

- lens: US5631780A/table-3
- source: US5631780A
- example: Table 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.7008
- f_number: 1.42
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Nikon with a long back focus, for reflex cameras. The focal length is
24.7 mm at f/1.42, with a half field of 42 degrees. It has 10 elements and two aspheric surfaces.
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
| 1 | not given | infinity | 1.42 | 42 | 4.3792 | 38.0585 |
| 2 | -0.0335 | 718.3334 | 1.42 | 42 | 3.5144 | 38.9286 |
| 3 | -0.1362 | 165.0567 | 1.42 | 42 | 0.8728 | 41.6509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.5552 | 2 | 1.77279 / 49.45 | element 1 |
| 2 | 26.0329 | 10 | air |  |
| 3 | 143.5939 | 4 | 1.80384 / 33.89 | element 2 |
| 4 | -547.582 | d4 | air |  |
| 5 | 33.7966 | 1.7 | 1.6935 / 53.75 | element 3 |
| 6 | 19.7272 | 5.9 | air | asphere |
| 7 | 58.5958 | 14 | 1.5168 / 64.1 | element 4 |
| 8 | 43.8608 | 0.1 | air |  |
| 9 | 29.9451 | 9.2 | 1.79631 / 40.9 | element 5 |
| 10 | -51.9722 | 0.1 | air |  |
| 11 | 1599.6127 | 1.5 | 1.5186 / 69.98 | element 6 |
| 12 | 45.2198 | 11.25 | air |  |
| 13 | -16.6289 | 1.5 | 1.86074 / 23.01 | element 7 |
| 14 | 46.1684 | 7 | 1.79631 / 40.9 | element 8 |
| 15 | -34.7946 | 0.1 | air | asphere |
| 16 | -348.5554 | 6 | 1.79668 / 45.37 | element 9 |
| 17 | -30.465 | 0.05 | air |  |
| 18 | -58.4044 | 4.6 | 1.7481 / 52.3 | element 10 |
| 19 | -28.392 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.2674 | -7.2667E-06 | -7.077E-08 | 2.6496E-10 | -1.1454E-12 |
| 15 | 1.9826 | 2.1325E-05 | 3.6943E-08 | -1.7325E-11 | 6.6039E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7008 | mm | 0.03 | printed | Table 3 in text.md |
| magnification_2 | magnification | position 2 | -0.0335 |  | 0.0003 | printed | Table 3 in text.md |
| magnification_3 | magnification | position 3 | -0.1362 |  | 0.0003 | printed | Table 3 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 38.0585 | mm | 0.01 | printed | Table 3 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 38.9286 | mm | 0.01 | printed | Table 3 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 41.6509 | mm | 0.01 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 3 are near settings, for objects at 718.3 and 165.1 mm in front of surface 1: the
  printed magnifications follow. The front group moves against the rest for focusing.
- The k of the patent is 1 + K: with K = k - 1 the light on the axis is sharp, with K = k it is not.
- The patent places the diaphragm in the wide space in the middle of the second group and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
