# Zoom lens, 4 elements, 31.875 to 48.75 mm, f/7.6 to 9.4

- lens: US5835287A/embodiment-5
- source: US5835287A
- example: Embodiment 5 (table 5) in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.875 to 48.75
- f_number: 7.6 to 9.4
- half_field_deg: 35.605 to 23.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 31.875 to 48.75 mm at f/7.6 to 9.4, with a
half field of 35.605 to 23.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 31.875 | 7.6 | 35.605 | 20.987 | 12.732 | 31.136 |
| 2 | 41.25 | 8.6 | 27.435 | 13.143 | 5.712 | 37.969 |
| 3 | 48.75 | 9.4 | 23.44 | 9.43 | 0.625 | 42.869 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.8088 | 1.5 | 1.618 / 63.38 | element 1 |
| 2 | 38.3621 | d2 | air |  |
| 3 | 30.5958 | 2.5 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -129.2749 | 1.25 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 13.6223 | 5 | 1.48749 / 70.41 | element 3 |
| 7 | 118.6414 | 4.519 | air |  |
| 8 | 45.4841 | 1.625 | 1.58518 / 30.24 | element 4, asphere |
| 9 | 16.4576 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.41641E-05 | 7.80665E-06 | -5.38821E-07 | 1.27981E-08 |
| 8 | 0 | -1.08278E-04 | 9.20355E-08 | -1.08018E-08 | 5.90974E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.875 | mm | 0.128 | printed | Embodiment 5 (table 5) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 31.136 | mm | 0.19125 | printed | Embodiment 5 (table 5) in text.md |
| f_2 | focal length | position 2 | 41.25 | mm | 0.165 | printed | Embodiment 5 (table 5) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.969 | mm | 0.2475 | printed | Embodiment 5 (table 5) in text.md |
| f_3 | focal length | position 3 | 48.75 | mm | 0.195 | printed | Embodiment 5 (table 5) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 42.869 | mm | 0.2925 | printed | Embodiment 5 (table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d2 as 21.649, 13.805 and 10.092. All three are 0.662 too large. With 0.662 less,
  all three focal lengths and all three image distances follow to 5 digits, and so do the printed
  focal lengths of the third group (58.735) and of its two parts (31.083 and -45.000). No single
  wrong digit elsewhere does this. The text does not say where the difference comes from.
- The table was read by an AI from the text of the patent and traced before it was taken.
