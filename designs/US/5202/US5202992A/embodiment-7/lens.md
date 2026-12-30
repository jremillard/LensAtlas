# Zoom lens, 12 elements, 8.8 to 50 mm, f/2 to 2.6

- lens: US5202992A/embodiment-7
- source: US5202992A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.8 to 50
- f_number: 2 to 2.6
- half_field_deg: 27.33 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens apparatus". It has 12 elements and 2
aspheric surfaces. The focal length is 8.8 to 50 mm at f/2 to 2.6, with a half field of 27.33 to 4.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.8 | 2 | 27.33 | 1.0354 | 17.5 | 7.2151 | 7.9296 | 1.8 |
| 2 | 27.01 | not given | not given | 11.3604 | 7.175 | 6.0712 | 9.0735 | 1.787207 |
| 3 | 50 | 2.6 | 4.7 | 15.8099 | 2.7255 | 10.6739 | 4.4708 | 1.796662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.958 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 24.34 | 4.8 | 1.51633 / 64.1 | element 2 |
| 3 | -57.064 | 0.2 | air |  |
| 4 | 17.374 | 3 | 1.62299 / 58.2 | element 3 |
| 5 | 48.892 | d5 | air |  |
| 6 | 28.254 | 0.7 | 1.72 / 43.7 | element 4 |
| 7 | 7.653 | 2.8 | air |  |
| 8 | -10.038 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 12.536 | 1.7 | 1.84666 / 23.9 | element 6 |
| 10 | -87.629 | d10 | air |  |
| 11 | 19.535 | 1.8 | 1.6968 / 55.5 | element 7, asphere |
| 12 | 132.663 | d12 | air |  |
| 13 | -133.448 | 2.4 | 1.6229 / 58.2 | element 8 |
| 14 | -21.333 | 0.65 | air |  |
| 15 | 24.868 | 0.95 | 1.84666 / 23.9 | element 9 |
| 16 | 9.646 | 3.7 | 1.6968 / 55.5 | element 10 |
| 17 | -44.06 | d17 | air |  |
| 18 | -50.791 | 1.5 | 1.51633 / 64.1 | element 11, asphere |
| 19 | 184.111 | 2 | air |  |
| 20 | infinity | 4.73 | 1.51633 / 64.1 | element 12 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -2.11982 | -4.49777E-05 | 9.14945E-08 | -5.38926E-09 | 1.23222E-10 |
| 18 | 13.3922 | -4.18551E-05 | 1.81397E-07 | -7.15397E-09 | 4.83427E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.8 | mm | 0.0352 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.8 | mm | 0.03 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 27.01 | mm | 0.108 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm in front of the third or the fourth lens component, without a
  number.
- The table was read by an AI from the text of the patent and traced before it was taken.
