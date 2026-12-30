# Zoom lens, 6 elements, 36.0207 to 68.0205 mm, f/3.92 to 7.4

- lens: US5760958A/embodiment-1
- source: US5760958A
- example: Table 1, First Embodiment in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0207 to 68.0205
- f_number: 3.92 to 7.4
- half_field_deg: 30.14 to 17.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens with antivibration function". It
has 6 elements and 1 aspheric surface. The focal length is 36.0207 to 68.0205 mm at f/3.92 to 7.4,
with a half field of 30.14 to 17.57 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.0207 | 3.92 | 30.14 | 13.5671 | 9.1463 |
| 2 | 50.01 | not given | not given | 7.1371 | 24.3519 |
| 3 | 68.0205 | 7.4 | 17.57 | 2.7532 | 43.9284 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.576 | 2.1 | 1.713 / 53.9 | element 1 |
| 2 | 37.117 | 1.45 | air |  |
| 3 | -16.032 | 1.3 | 1.744 / 45 | element 2 |
| 4 | 16.151 | 4.8 | 1.5186 / 69.9 | element 3 |
| 5 | -15.887 | 0.3 | air |  |
| 6 | 80.564 | 2.1 | 1.61272 / 58.5 | element 4 |
| 7 | -24.119 | 1.1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -37.746 | 2.9 | 1.81474 / 37 | element 5, asphere |
| 10 | -21.007 | 3.7 | air |  |
| 11 | -11.731 | 1.4 | 1.74443 / 49.5 | element 6 |
| 12 | -79.006 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.011E-05 | 3.018E-07 | 1.649E-09 | 1.644E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0207 | mm | 0.144 | printed | Table 1, First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1463 | mm | 0.2161242 | printed | Table 1, First Embodiment in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | Table 1, First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.3519 | mm | 0.30006 | printed | Table 1, First Embodiment in text.md |
| f_3 | focal length | position 3 | 68.0205 | mm | 0.272 | printed | Table 1, First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.9284 | mm | 0.408123 | printed | Table 1, First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 9 is printed -34.746 and taken as -37.746. With it the three focal
  lengths and image distances agree with the printed ones within 0.01 %.
- The patent writes the asphere with 1 - k (h/r)², where k = 0 would be a parabola (K = -1), and
  prints k = 0. K = 0, a sphere, is kept: the light on the axis is sharper with it at all three
  positions. The difference is small.
- The table was read by an AI from the text of the patent and traced before it was taken.
