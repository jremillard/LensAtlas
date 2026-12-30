# Zoom lens, 25 elements, 8.75 to 127 mm, f/1.72 to 2.24

- lens: US5579172A/table-11
- source: US5579172A
- example: Table 11 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 25 elements and 2
aspheric surfaces. The focal length is 8.75 to 127 mm at f/1.72 to 2.24. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d18 | d21 | d41 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | 0.7767 | 40.1399 | 7.2725 | 1.23 |
| 2 | 40 | 1.9628550634 | 30.3742 | 6.465 | 11.35 | 1.23 |
| 3 | 127 | 2.24 | 39.8224 | 4.5761 | 3.7906 | 1.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -322.788 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 159.626 | 1.8 | air |  |
| 3 | 142.178 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 142.178 | 10.9 | 1.43875 / 95 | element 3 |
| 5 | -145.284 | 7.16 | air |  |
| 6 | 90.253 | 9.5 | 1.59319 / 67.9 | element 4 |
| 7 | -276.046 | 0.1 | air |  |
| 8 | 47.986 | 7.55 | 1.59319 / 67.9 | element 5 |
| 9 | 143.5 | d9 | air |  |
| 10 | 127.397 | 0.9 | 1.90265 / 35.8 | element 6 |
| 11 | 11.766 | 5.2 | air |  |
| 12 | -54.11 | 2.7 | 1.86074 / 23 | element 7 |
| 13 | -21.171 | 0.9 | 1.7481 / 52.3 | element 8 |
| 14 | 30.955 | 0.3 | 1.49521 / 56.3 | element 9 |
| 15 | 30.955 | 0.1 | air | asphere |
| 16 | 24.513 | 6.1 | 1.6175 / 30.8 | element 10 |
| 17 | -15.672 | 1 | 1.84042 / 43.3 | element 11 |
| 18 | -57.371 | d18 | air |  |
| 19 | -25.48 | 0.9 | 1.80411 / 46.4 | element 12 |
| 20 | 48.765 | 2.6 | 1.86074 / 23 | element 13 |
| 21 | -191.637 | d21 | air |  |
| 22 | -65.937 | 2.95 | 1.4645 / 65.8 | element 14 |
| 23 | -30.749 | 0.1 | air |  |
| 24 | 63.117 | 4.1 | 1.4645 / 65.8 | element 15 |
| 25 | -115.594 | 0.1 | air |  |
| 26 | 57.813 | 7.1 | 1.4645 / 65.8 | element 16 |
| 27 | -37.21 | 1.2 | 1.86994 / 39.8 | element 17 |
| 28 | -83.331 | 36.88 | air |  |
| 29 | 37.021 | 6.4 | 1.4645 / 65.8 | element 18 |
| 30 | -55.587 | 0.7 | air |  |
| 31 | -76.62 | 1 | 1.86994 / 39.8 | element 19 |
| 32 | 28.748 | 6.9 | 1.4645 / 65.8 | element 20 |
| 33 | -52.949 | 0.1 | air |  |
| 34 | 154.781 | 5.5 | 1.50137 / 56.5 | element 21 |
| 35 | -26.926 | 1 | 1.84042 / 43.3 | element 22 |
| 36 | -91.574 | 0.1 | air |  |
| 37 | 29.882 | 4.6 | 1.4645 / 65.8 | element 23 |
| 38 | -506.119 | 10 | air |  |
| 39 | infinity | 30 | 1.60342 / 38.1 | element 24 |
| 40 | infinity | 16.2 | 1.5168 / 64.1 | element 25 |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.9534E-07 | 2.1461E-11 | -1.7069E-14 | 0 |
| 15 | 0 | -3.8567E-05 | 4.7754E-08 | -1.2011E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | Table 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.23 | mm | 0.0525 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Table 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.23 | mm | 0.24 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | Table 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.23 | mm | 0.762 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text prints radius 2 as 59.626 and radii 3 and 4 as 42.178. The leading 1 is lost: with
  159.626 and 142.178 all three focal lengths, the constant image distance and the printed condition
  value (8) = 0.703 follow.
- The printed departures of both aspheres from their spheres, 0.606 and 0.240 mm, follow from the
  printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
