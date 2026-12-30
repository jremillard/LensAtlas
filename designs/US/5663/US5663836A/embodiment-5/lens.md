# Zoom lens, 4 elements, 28 to 60 mm, f/4.6 to 6.78

- lens: US5663836A/embodiment-5
- source: US5663836A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 60
- f_number: 4.6 to 6.78
- half_field_deg: 37.65 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 4 elements and 4 aspheric surfaces. The focal length is 28 to 60 mm at f/4.6 to
6.78, with a half field of 37.65 to 19.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.65 | 34.863 | 37.7 |
| 2 | 41 | 5.48 | 27.78 | 17.308 | 46.5 |
| 3 | 60 | 6.78 | 19.8 | 5.335 | 59.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.782 | 1.8 | 1.70154 / 41.24 | element 1, asphere |
| 2 | 16.302 | 6.78 | air | asphere |
| 3 | 22.211 | 3.4 | 1.80518 / 25.43 | element 2 |
| 4 | 34.082 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.702 | 11.99 | 1.497 / 81.61 | element 3, asphere |
| 7 | -141.307 | 1.12 | air |  |
| 8 | -67.225 | 1.75 | 1.72151 / 29.24 | element 4, asphere |
| 9 | 54.919 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0227 | 8.9503E-06 | -2.2491E-08 | 2.2777E-11 | 0 |
| 2 | -0.154 | 5.9062E-06 | 2.1591E-08 | -2.2459E-10 | 0 |
| 6 | 0.2248 | -2.6776E-05 | 1.6761E-07 | -7.9024E-09 | 6.4742E-11 |
| 8 | 0.6355 | -1.3223E-04 | -1.1823E-06 | 3.0622E-09 | -3.5826E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.7 | mm | 0.06 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 41 | mm | 0.164 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.5 | mm | 0.06 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.5 | mm | 0.06 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
