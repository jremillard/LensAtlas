# Zoom lens, 10 elements, 24.1 to 48.8 mm, f/3.59 to 4.82

- lens: US5721642A/embodiment-10
- source: US5721642A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 24.1 to 48.8
- f_number: 3.59 to 4.82
- half_field_deg: 41.18 to 23.585
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 24.1 to 48.8 mm at f/3.59 to 4.82, with a half field of 41.18 to 23.585
degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 25.85 | infinity | 3.59 | 41.18 | 26.10426 | 3.47119 | 6.72166 | 38.0413 |
| 2 | 35 | infinity | 4.06 | 31.525 | 12.71992 | 9.09754 | 14.47964 | 38.0414 |
| 3 | 48.8 | infinity | 4.82 | 23.585 | 1.58658 | 8.05943 | 26.6511 | 38.04156 |
| 4 | 24.1 | 381.23 | not given | not given | 29.15901 | 0.41644 | 6.72166 | 38.04131 |
| 5 | 32.351 | 381.2299 | not given | not given | 15.65564 | 6.16182 | 14.47964 | 38.0414 |
| 6 | 43.925 | 381.2297 | not given | not given | 4.63303 | 5.01298 | 26.6511 | 38.04157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9136 | 2.25 | 1.64 / 60 | element 1 |
| 2 | 14.8847 | 8 | air | asphere |
| 3 | 57.9384 | 1.44 | 1.6968 / 55.6 | element 2 |
| 4 | 21.4272 | 4.14 | air |  |
| 5 | 22.6601 | 3.6 | 1.73038 / 25.5 | element 3 |
| 6 | 39.3975 | d6 | air |  |
| 7 | 141.9564 | 2.2 | 1.59319 / 67.9 | element 4 |
| 8 | -30.3117 | 0.37 | air |  |
| 9 | -34.146 | 0.9 | 1.7847 / 26.1 | element 5 |
| 10 | -51.9266 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 19.2304 | 2.6394 | 1.66755 / 42 | element 6 |
| 13 | 69.8977 | 1.9603 | air |  |
| 14 | -42.4063 | 5.5739 | 1.75692 / 31.6 | element 7 |
| 15 | 25.3216 | 1.1 | air |  |
| 16 | 138.5052 | 3.1182 | 1.53996 / 59.6 | element 8 |
| 17 | -22.6525 | 2.8 | air |  |
| 18 | -83.5118 | 2.3534 | 1.5186 / 70 | element 9 |
| 19 | -30.5445 | d19 | air |  |
| 20 | -21.7666 | 1.7864 | 1.5168 / 64.1 | element 10 |
| 21 | -25.1077 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 2 | -0.2751 | 3.6018E-11 | -1.8653E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.85 | mm | 0.103 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
