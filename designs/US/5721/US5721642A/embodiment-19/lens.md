# Zoom lens, 10 elements, 22.891 to 49 mm, f/3.97 to 5.62

- lens: US5721642A/embodiment-19
- source: US5721642A
- example: Embodiment 19 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 22.891 to 49
- f_number: 3.97 to 5.62
- half_field_deg: 42.35 to 23.86
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 22.891 to 49 mm at f/3.97 to 5.62, with a half field of 42.35 to 23.86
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

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 24.5 | infinity | 3.97 | 42.35 | 27.37057 | 3.43385 | 48.5039 |
| 2 | 35 | infinity | 4.63 | 31.635 | 11.99727 | 8.59145 | 58.71954 |
| 3 | 49 | infinity | 5.62 | 23.86 | 1.93247 | 5.24725 | 72.12836 |
| 4 | 22.891 | 379.7357 | not given | not given | 30.51639 | 0.28803 | 48.50391 |
| 5 | 32.364 | 379.7357 | not given | not given | 15.09256 | 5.49616 | 58.71956 |
| 6 | 44.068 | 379.7359 | not given | not given | 5.19064 | 1.98908 | 72.1284 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.5419 | 2.7692 | 1.5168 / 64.1 | element 1 |
| 2 | 777.1284 | 0.2769 | air |  |
| 3 | 73.3356 | 2.3077 | 1.64 / 60 | element 2 |
| 4 | 14.8646 | 7.8 | air | asphere |
| 5 | 28.8487 | 2 | 1.6968 / 55.6 | element 3 |
| 6 | 21.1112 | 2 | air |  |
| 7 | 18.2571 | 4 | 1.73038 / 25.5 | element 4 |
| 8 | 24.0542 | d8 | air |  |
| 9 | 192.6173 | 2.1357 | 1.56384 / 60.7 | element 5 |
| 10 | -34.0596 | 0.9286 | 1.79504 / 28.6 | element 6 |
| 11 | -41.2855 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 18.8781 | 2.729 | 1.66755 / 42 | element 7 |
| 14 | 67.5287 | 1.1706 | air |  |
| 15 | -29.6285 | 5.5702 | 1.75692 / 31.6 | element 8 |
| 16 | 29.1265 | 1.0909 | air |  |
| 17 | -182.8014 | 3.2751 | 1.59319 / 67.9 | element 9 |
| 18 | -27.2905 | 0.7839 | air |  |
| 19 | -104.51 | 1.8182 | 1.5168 / 64.1 | element 10 |
| 20 | -19.9302 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.2835 | -7.84E-07 | 1.26E-09 | -4.73E-12 | 1.94E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glass behind surface 7 is printed as 1.13038. Used here: 1.73038, the glass with
  the printed Abbe number 25.5 (embodiments 6, 16 and 21 use it).
- The space d8 of position 3 is printed as 4.93247. Used here: 1.93247. Then d8 + d11 is the same
  far and near, as at the other positions, and the focal length is 49.00 as printed.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
