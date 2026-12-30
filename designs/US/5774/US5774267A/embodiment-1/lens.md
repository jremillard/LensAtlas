# Zoom lens, 16 elements, 27.483 to 77.5 mm, f/2.9

- lens: US5774267A/embodiment-1
- source: US5774267A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 27.483 to 77.5
- f_number: 2.9
- half_field_deg: 38 to 15.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements and 2 aspheric
surfaces. The focal length is 27.483 to 77.5 mm at f/2.9, with a half field of 38 to 15.35 degrees.
The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15, the front of the fourth group.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d10 | d14 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | infinity | 2.9 | 38 | 53.167 | 7.339 | 5.227 | 15.835 | 39.709 |
| 2 | 43 | infinity | 2.9 | not given | 25.058 | 10.448 | 13.372 | 11.083 | 45.976 |
| 3 | 77.5 | infinity | 2.9 | 15.35 | 2.215 | 7.339 | 33.887 | 3.033 | 58.847 |
| 4 | 27.483 | 402.423 | not given | not given | 57.865 | 2.641 | 5.227 | 15.835 | 39.7085 |
| 5 | 40.456 | 417.763 | not given | not given | 29.985 | 5.521 | 13.372 | 11.083 | 45.97545 |
| 6 | 69.24 | 418.38 | not given | not given | 8.081 | 1.473 | 33.887 | 3.033 | 58.84449 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.821 | 2.3 | 1.603 / 65.42 | element 1 |
| 2 | 38.043 | 12 | air |  |
| 3 | -231.495 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 40.839 | 1 | air | asphere |
| 5 | 47.012 | 4.4 | 1.86074 / 23.01 | element 3 |
| 6 | 73.319 | d6 | air |  |
| 7 | 65.035 | 1.6 | 1.86074 / 23.01 | element 4 |
| 8 | 38.333 | 8.6 | 1.5168 / 64.1 | element 5 |
| 9 | -70.833 | 1.6 | 1.80458 / 25.5 | element 6 |
| 10 | -93.025 | d10 | air |  |
| 11 | 86.878 | 3.6 | 1.62041 / 60.14 | element 7 |
| 12 | 248.983 | 0.1 | air |  |
| 13 | 56.519 | 6 | 1.6968 / 55.6 | element 8 |
| 14 | -9584.425 | d14 | air |  |
| 15 | -59.348 | 2.2 | 1.90265 / 35.72 | element 9 |
| 16 | -47.283 | 1.4 | 1.5168 / 64.1 | element 10 |
| 17 | 97.556 | 2.5 | air | asphere |
| 18 | -85.325 | 1.4 | 1.49782 / 82.52 | element 11 |
| 19 | 35.214 | 2.6 | 1.80458 / 25.5 | element 12 |
| 20 | 127.209 | d20 | air |  |
| 21 | 559.371 | 1.4 | 1.86074 / 23.01 | element 13 |
| 22 | 40.585 | 7.3 | 1.49782 / 82.52 | element 14 |
| 23 | -45.943 | 0.1 | air |  |
| 24 | 61.51 | 7 | 1.67025 / 57.53 | element 15 |
| 25 | -88.316 | 5.2 | air |  |
| 26 | -32.632 | 2 | 1.80454 / 39.61 | element 16 |
| 27 | -49.129 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.0842 | 7.1296E-08 | -3.0702E-10 | 5.0743E-13 | -1.5016E-16 |
| 17 | -4.946 | -3.5252E-06 | 9.6494E-09 | -7.6024E-11 | 1.7602E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.709 | mm | 0.1734 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 43 | mm | 0.172 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.976 | mm | 0.258 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.847 | mm | 0.465 | printed | First Embodiment in text.md |
| magnification_4 | magnification | position 4 | -0.063 |  | 0.0004 | printed | First Embodiment in text.md |
| magnification_5 | magnification | position 5 | -0.0917 |  | 0.0005502 | printed | First Embodiment in text.md |
| magnification_6 | magnification | position 6 | -0.1672 |  | 0.0010032 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is between the third and the fourth lens group. The front of the
  fourth group is used; in embodiments 3 and 5 the stop is 2.8 mm in front of the group behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
