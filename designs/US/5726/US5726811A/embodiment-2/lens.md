# Zoom lens, embodiment 2

- lens: US5726811A/embodiment-2
- source: US5726811A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 34.294 to 81.957
- f_number: 4.09 to 9.78
- half_field_deg: 31.55 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 1 aspheric surface. The focal length is 34.294 to 81.957 mm at f/4.09 to 9.78, with a
half field of 31.55 to 14.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 34.294 | 4.09 | 31.55 | 8.564 | 8.496 |
| 2 | 81.957 | 9.78 | 14.75 | 2.2 | 48.4235 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.491 | 1.57 | 1.51742 / 52.15 | element 1 |
| 2 | 52.178 | 0.82 | air |  |
| 3 | -14.86 | 4.62 | 1.835 / 42.98 | element 2 |
| 4 | 14.86 | 2.85 | 1.51823 / 58.96 | element 3 |
| 5 | -12.678 | 0.58 | air |  |
| 6 | 21.477 | 2.78 | 1.48749 / 70.44 | element 4 |
| 7 | -21.477 | 1.25 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -32.044 | 2.06 | 1.80518 / 25.46 | element 5, asphere |
| 10 | -14.798 | 2.06 | air |  |
| 11 | -11.489 | 0.95 | 1.834 / 37.34 | element 6 |
| 12 | -76.957 | 3.51 | air |  |
| 13 | -10.253 | 1.01 | 1.5168 / 64.2 | element 7 |
| 14 | -21.953 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.0562578615 | 3.758393429605E-05 | -2.378316850648E-08 | 7.140053369628E-09 | -6.619121795638E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.294 | mm | 0.137 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.496 | mm | 0.205764 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 81.957 | mm | 0.328 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.4235 | mm | 0.491742 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints r9 = 32.044 and r14 = -21.253. Without a minus sign at r9 the lens does not form
  an image; with -32.044 and r14 = -21.953 the focal lengths and image distances of both positions
  come out as printed, so these are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
