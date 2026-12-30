# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67

- lens: US5663836A/embodiment-15
- source: US5663836A
- example: Embodiment 15 in text.md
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 36.207 | 34.6 |
| 2 | 44.3 | 5.79 | 25.995 | 15.388 | 45.7 |
| 3 | 70 | 7.67 | 17.15 | 2.258 | 63.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.284 | 1.8 | 1.834 / 37.16 | element 1 |
| 2 | 17.355 | 6.85 | air | asphere |
| 3 | 26.658 | 3.8 | 1.84666 / 23.78 | element 2 |
| 4 | 50.879 | d4 | air |  |
| 5 | 12.187 | 3 | 1.497 / 81.61 | element 3 |
| 6 | 53.19 | 1.4 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 26.721 | 5.07 | 1.56384 / 60.69 | element 4, asphere |
| 9 | -48.109 | 1.5 | 1.7552 / 27.51 | element 5 |
| 10 | 63.692 | 3.45 | air |  |
| 11 | -23.361 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -53.602 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.3202 | 1.1404E-06 | 4.8004E-09 | -4.8534E-11 |
| 8 | 0 | -1.1014E-05 | -5.4627E-08 | 1.6032E-09 |
| 11 | 0.0155 | -1.2821E-04 | -7.9347E-07 | -2.1236E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 15 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.6 | mm | 0.06 | printed | Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 15 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.7 | mm | 0.06 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 15 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.1 | mm | 0.06 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
