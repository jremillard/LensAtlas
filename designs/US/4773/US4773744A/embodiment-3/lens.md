# Zoom lens, 10 elements, 42.32 to 100.285 mm, f/4.66 to 6.3

- lens: US4773744A/embodiment-3
- source: US4773744A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 42.32 to 100.285
- f_number: 4.66 to 6.3
- half_field_deg: 27.07 to 12.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system with a high
zooming ratio". It has 10 elements and 1 aspheric surface. The focal length is 42.32 to 100.285 mm
at f/4.66 to 6.3, with a half field of 27.07 to 12.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 42.32 | 4.66 | 27.07 | 3.418 | 15.977 | 12.58188 |
| 2 | 65.427 | not given | not given | 8.457 | 8.12 | 32.98813 |
| 3 | 100.285 | 6.3 | 12.17 | 11.922 | 2.5 | 63.40091 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.1043 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 47.546 | 0.3 | air |  |
| 3 | 36.131 | 5.7526 | 1.603 / 65.48 | element 2 |
| 4 | -90.2949 | d4 | air |  |
| 5 | -34.0683 | 1.3 | 1.8061 / 40.95 | element 3 |
| 6 | 20.9841 | 0.8 | air |  |
| 7 | 21.9772 | 2.5064 | 1.80518 / 25.43 | element 4 |
| 8 | -158.647 | 12.5417 | air |  |
| 9 | infinity | 1.9126 | air | stop |
| 10 | -49.9427 | 3.1886 | 1.62374 / 47.1 | element 5 |
| 11 | -24.373 | 0.1003 | air |  |
| 12 | 27.7653 | 4 | 1.607 / 54.98 | element 6 |
| 13 | -35.8977 | 1.0889 | air |  |
| 14 | -17.0433 | 1.9157 | 1.68893 / 31.08 | element 7 |
| 15 | 27.5919 | 2.335 | air |  |
| 16 | 47.4714 | 3.2857 | 1.56873 / 63.16 | element 8 |
| 17 | -16.6553 | d17 | air |  |
| 18 | -34.4099 | 3.2968 | 1.80518 / 25.43 | element 9 |
| 19 | -17.9647 | 1.5001 | air |  |
| 20 | -16.9841 | 1.6014 | 1.7725 / 49.66 | element 10, asphere |
| 21 | 96.8592 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -3.0778E-06 | 6.6899E-09 | 2.3522E-11 | -1.2635E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.32 | mm | 0.169 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 65.427 | mm | 0.262 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 100.285 | mm | 0.401 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
