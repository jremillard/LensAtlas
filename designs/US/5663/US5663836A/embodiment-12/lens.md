# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.68

- lens: US5663836A/embodiment-12
- source: US5663836A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.68
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 4 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.68, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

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
| 1 | 28 | 4.6 | 37.65 | 29.964 | 40 |
| 2 | 44.3 | 5.79 | 25.995 | 13.528 | 53.5 |
| 3 | 70 | 7.68 | 17.15 | 3.163 | 74.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.986 | 1.8 | 1.7859 / 44.18 | element 1, asphere |
| 2 | 13.687 | 6.6 | air | asphere |
| 3 | 21.684 | 4.1 | 1.80518 / 25.43 | element 2 |
| 4 | 35.749 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.249 | 9.46 | 1.497 / 81.61 | element 3, asphere |
| 7 | -81.062 | 1.08 | air |  |
| 8 | -60.268 | 1.8 | 1.7552 / 27.51 | element 4 |
| 9 | 87.061 | 2.99 | 1.64 / 60.09 | element 5 |
| 10 | -63.052 | 1.94 | air |  |
| 11 | -33.445 | 1.8 | 1.6935 / 50.81 | element 6, asphere |
| 12 | -94.432 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.0799E-06 | 9.5516E-09 | -3.933E-12 | 0 |
| 2 | -0.372 | -8.6532E-06 | -8.7852E-09 | -1.4244E-10 | 0 |
| 6 | 0 | -9.08394E-06 | -6.6957E-08 | 8.6781E-10 | -5.2146E-12 |
| 11 | -0.1382 | -8.5415E-05 | -4.2285E-07 | -7.2431E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40 | mm | 0.06 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.5 | mm | 0.06 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.8 | mm | 0.06 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0099 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
