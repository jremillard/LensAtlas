# Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.43

- lens: US5631780A/table-4
- source: US5631780A
- example: Table 4 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.7
- f_number: 1.43
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Nikon with a long back focus, for reflex cameras. The focal length is
24.7 mm at f/1.43, with a half field of 42 degrees. It has 10 elements and two aspheric surfaces.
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
| 1 | not given | infinity | 1.43 | 42 | 3.9002 | 37.9282 |
| 2 | -0.0336 | 716.8762 | 1.43 | 42 | 3.0499 | 38.7853 |
| 3 | -0.1291 | 174.8345 | 1.43 | 42 | 0.6624 | 41.2639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.5738 | 2 | 1.77279 / 49.45 | element 1 |
| 2 | 24.3546 | 10.4557 | air |  |
| 3 | 63.6858 | 4 | 1.80384 / 33.89 | element 2 |
| 4 | 141.8001 | d4 | air |  |
| 5 | 37.9726 | 1.7 | 1.6935 / 53.72 | element 3 |
| 6 | 18.6811 | 6.1344 | air | asphere |
| 7 | 109.6332 | 10 | 1.5168 / 64.1 | element 4 |
| 8 | 50.3712 | 0.1 | air |  |
| 9 | 28.3946 | 10 | 1.84042 / 43.35 | element 5 |
| 10 | -41.4055 | 5 | 1.58913 / 61.09 | element 6 |
| 11 | 191.8857 | 10 | air |  |
| 12 | -17.1388 | 1.5 | 1.86074 / 23.01 | element 7 |
| 13 | 120.7003 | 4.5 | 1.79631 / 40.9 | element 8 |
| 14 | -35.7522 | 0.1 | air | asphere |
| 15 | -367.629 | 6.5 | 1.7481 / 52.3 | element 9 |
| 16 | -26.621 | 0.05 | air |  |
| 17 | -61.3511 | 5 | 1.713 / 53.93 | element 10 |
| 18 | -27.8327 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.1588 | -1.0093E-05 | -7.9479E-08 | 2.418E-10 | -1.3534E-12 |
| 14 | 1.9622 | 2.6082E-05 | 4.3966E-08 | -3.7737E-11 | -1.3849E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.03 | printed | Table 4 in text.md |
| magnification_2 | magnification | position 2 | -0.0336 |  | 0.0003 | printed | Table 4 in text.md |
| magnification_3 | magnification | position 3 | -0.1291 |  | 0.0003 | printed | Table 4 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 37.9282 | mm | 0.01 | printed | Table 4 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 38.7853 | mm | 0.01 | printed | Table 4 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 41.2639 | mm | 0.01 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2 and 3 are near settings, for objects at 716.9 and 174.8 mm in front of surface 1: the
  printed magnifications follow. The front group moves against the rest for focusing.
- The k of the patent is 1 + K: with K = k - 1 the light on the axis is sharp, with K = k it is not.
- The patent places the diaphragm in the wide space in the middle of the second group and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
