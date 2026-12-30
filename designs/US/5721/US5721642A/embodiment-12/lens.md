# Zoom lens, 10 elements, 32.34 to 68 mm, f/3.61 to 4.61

- lens: US5721642A/embodiment-12
- source: US5721642A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 32.34 to 68
- f_number: 3.61 to 4.61
- half_field_deg: 32.05 to 18.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 32.34 to 68 mm at f/3.61 to 4.61, with a half field of 32.05 to 18.49
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | infinity | 3.61 | 32.05 | 33.08385 | 12.42458 | 3.92552 | 39.88426 |
| 2 | 50 | infinity | 4.08 | 24.035 | 15.55442 | 16.2387 | 17.64084 | 39.88427 |
| 3 | 68 | infinity | 4.61 | 18.49 | 3.82044 | 10.62519 | 34.98832 | 39.88434 |
| 4 | 32.34 | 460.6341 | not given | not given | 39.85425 | 5.65418 | 3.92552 | 39.88422 |
| 5 | 44.599 | 460.6341 | not given | not given | 22.04028 | 9.75284 | 17.64084 | 39.88423 |
| 6 | 59.204 | 460.634 | not given | not given | 10.46333 | 3.9823 | 34.98832 | 39.88428 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.4394 | 1.9813 | 1.57309 / 42.7 | element 1 |
| 2 | 21.3054 | 10.4895 | air |  |
| 3 | -321.3854 | 1.3986 | 1.72 / 50.2 | element 2 |
| 4 | 48.7004 | 0.5827 | air |  |
| 5 | 31.3413 | 4.1958 | 1.79504 / 28.6 | element 3 |
| 6 | 71.2763 | d6 | air |  |
| 7 | 41.3074 | 4.662 | 1.6228 / 57 | element 4 |
| 8 | -60 | 1.1655 | 1.67163 / 38.8 | element 5 |
| 9 | -329.9649 | 1.1655 | air |  |
| 10 | 25.0017 | 1.1655 | 1.80454 / 39.6 | element 6 |
| 11 | 21.3604 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 18.1079 | 4.662 | 1.64 / 60 | element 7 |
| 14 | 62.6501 | 1.7483 | air |  |
| 15 | -88.436 | 7 | 1.7495 / 35.2 | element 8 |
| 16 | 19.517 | 2.331 | air |  |
| 17 | 65.4577 | 4 | 1.77279 / 49.5 | element 9 |
| 18 | -46.2966 | d18 | air |  |
| 19 | 174.5061 | 3 | 1.64 / 60 | element 10, asphere |
| 20 | -1067.7624 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 3.1795E-06 | 2.0784E-09 | -3.4864E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
