# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67

- lens: US5663836A/embodiment-14
- source: US5663836A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.67
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 3 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.67, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 32.167 | 32.6 |
| 2 | 44.3 | 5.79 | 25.995 | 13.825 | 43.8 |
| 3 | 70 | 7.67 | 17.15 | 2.257 | 61.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.028 | 1.8 | 1.795 / 45.29 | element 1 |
| 2 | 16.547 | 7.07 | air | asphere |
| 3 | 24.093 | 3.8 | 1.7847 / 26.3 | element 2 |
| 4 | 39.821 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 12.815 | 4.53 | 1.58267 / 46.33 | element 3, asphere |
| 7 | -19.574 | 1.5 | 1.7618 / 27.11 | element 4 |
| 8 | 112 | 1.68 | air |  |
| 9 | 63.236 | 6.1 | 1.60311 / 60.7 | element 5 |
| 10 | -40.259 | 3.59 | air |  |
| 11 | -16.931 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -96.388 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2396 | 1.5701E-06 | 4.9298E-09 | -8.2827E-11 | 0 |
| 6 | 0 | 6.0138E-07 | 3.6793E-08 | 7.2518E-11 | 1.3366E-11 |
| 11 | 0 | -1.199E-04 | -7.1125E-07 | -1.7743E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 14 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 32.6 | mm | 0.06 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 14 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.8 | mm | 0.06 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 14 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.5 | mm | 0.06 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is printed as -19.474. With -19.574 all three focal lengths follow within
  0.005 % and the image distances to all printed digits (0.5 % off before), so that is used.
- A4 of surface 11 is printed as +0.11990 x 10^-3; the lens is only sharp with the minus sign, as in
  the other embodiments.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
