# Zoom lens, 16 elements, 27.517 to 77.5 mm, f/2.9

- lens: US5774267A/embodiment-2
- source: US5774267A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 27.517 to 77.5
- f_number: 2.9
- half_field_deg: 37.8 to 15.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements and 2 aspheric
surfaces. The focal length is 27.517 to 77.5 mm at f/2.9, with a half field of 37.8 to 15.35
degrees. The table gives 6 positions.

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
| 1 | 28.9 | infinity | 2.9 | 37.8 | 51.82 | 12.167 | 5.392 | 15.16 | 40.245 |
| 2 | 43 | infinity | 2.9 | not given | 24.27 | 9.167 | 13.537 | 11.01 | 46.214 |
| 3 | 77.5 | infinity | 2.9 | 15.35 | 1.164 | 7.058 | 34.052 | 2.76 | 59.246 |
| 4 | 27.517 | 398.916 | not given | not given | 56.566 | 7.421 | 5.392 | 15.16 | 40.24474 |
| 5 | 40.444 | 419.501 | not given | not given | 29.183 | 4.254 | 13.537 | 11.01 | 46.214 |
| 6 | 69.241 | 419.419 | not given | not given | 7.031 | 1.192 | 34.052 | 2.76 | 59.24487 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.747 | 2.3 | 1.603 / 65.42 | element 1 |
| 2 | 37.527 | 12 | air |  |
| 3 | -224.843 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 41.321 | 1 | air | asphere |
| 5 | 47.809 | 4.4 | 1.86074 / 23.01 | element 3 |
| 6 | 83.643 | d6 | air |  |
| 7 | 63.547 | 1.6 | 1.86074 / 23.01 | element 4 |
| 8 | 36.989 | 8.6 | 1.5168 / 64.1 | element 5 |
| 9 | -66.654 | 1.6 | 1.80458 / 25.5 | element 6 |
| 10 | -90.269 | d10 | air |  |
| 11 | 109.63 | 3.6 | 1.62041 / 60.14 | element 7 |
| 12 | 346.358 | 0.1 | air |  |
| 13 | 54.788 | 6 | 1.6968 / 55.6 | element 8 |
| 14 | -1471.913 | d14 | air |  |
| 15 | -62.686 | 2.2 | 1.90265 / 35.72 | element 9 |
| 16 | -48.003 | 1.4 | 1.5168 / 64.1 | element 10 |
| 17 | 88.52 | 2.5 | air | asphere |
| 18 | -78.612 | 1.4 | 1.49782 / 82.52 | element 11 |
| 19 | 33.201 | 2.6 | 1.80458 / 25.5 | element 12 |
| 20 | 123.9 | d20 | air |  |
| 21 | 413.396 | 1.4 | 1.86074 / 23.01 | element 13 |
| 22 | 37.162 | 7.3 | 1.49782 / 82.52 | element 14 |
| 23 | -50.367 | 0.1 | air |  |
| 24 | 63.743 | 7 | 1.67025 / 57.53 | element 15 |
| 25 | -70.907 | 5.2 | air |  |
| 26 | -33.164 | 2 | 1.80454 / 39.61 | element 16 |
| 27 | -51.045 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.0842 | 4.7358E-08 | -4.6171E-10 | 7.2146E-13 | -2.0611E-16 |
| 17 | -4.946 | -2.9044E-06 | 1.166E-08 | -8.3609E-11 | 1.906E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.245 | mm | 0.1734 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 43 | mm | 0.172 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.214 | mm | 0.258 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.246 | mm | 0.465 | printed | Second Embodiment in text.md |
| magnification_4 | magnification | position 4 | -0.0637 |  | 0.0004 | printed | Second Embodiment in text.md |
| magnification_5 | magnification | position 5 | -0.0916 |  | 0.0005496 | printed | Second Embodiment in text.md |
| magnification_6 | magnification | position 6 | -0.1672 |  | 0.0010032 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text only says that the stop is between the third and the fourth lens group. The front of the
  fourth group is used; in embodiments 3 and 5 the stop is 2.8 mm in front of the group behind it.
- The near object distances and magnifications are printed here as those of embodiment 1. The twin
  patent US5847875A prints others for this lens (398.916, 419.501 and 419.419 mm). They are used
  here, and the traced image then falls on the printed plane. The radius of surface 6 is 83.641 here
  and 83.643 in the twin; the latter is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
