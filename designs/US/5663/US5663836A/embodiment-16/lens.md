# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.58

- lens: US5663836A/embodiment-16
- source: US5663836A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.58
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 3 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.58, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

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
| 1 | 28 | 4.6 | 37.65 | 33.731 | 34 |
| 2 | 44.3 | 5.75 | 25.995 | 14.62 | 45.6 |
| 3 | 70 | 7.58 | 17.15 | 2.568 | 63.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.798 | 1.8 | 1.7725 / 49.66 | element 1 |
| 2 | 15.707 | 6.6 | air | asphere |
| 3 | 23.587 | 3.8 | 1.7552 / 27.51 | element 2 |
| 4 | 42.595 | d4 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 14.371 | 4.23 | 1.57444 / 56.47 | element 3 |
| 7 | -26.533 | 1.5 | 1.71736 / 29.51 | element 4 |
| 8 | 68.286 | 2.37 | air |  |
| 9 | 34.993 | 6.76 | 1.6223 / 53.2 | element 5 |
| 10 | -163.71 | 3.83 | air |  |
| 11 | -25.291 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -170.721 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.4388 | 1.5423E-07 | 3.4968E-08 | -9.141E-12 |
| 4 | -0.0025 | 1.8902E-06 | -3.7451E-08 | 8.3311E-11 |
| 11 | 0 | -9.498E-05 | -5.0074E-07 | -6.2729E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 16 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34 | mm | 0.06 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 16 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.6 | mm | 0.06 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 16 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.8 | mm | 0.06 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0078 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
