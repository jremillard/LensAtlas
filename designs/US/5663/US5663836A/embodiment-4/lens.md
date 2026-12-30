# Zoom lens, 5 elements, 35 to 90 mm, f/5.6 to 9.92

- lens: US5663836A/embodiment-4
- source: US5663836A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 90
- f_number: 5.6 to 9.92
- half_field_deg: 31.68 to 13.495
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 3 aspheric surfaces. The focal length is 35 to 90 mm at f/5.6 to
9.92, with a half field of 31.68 to 13.495 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 35 | 5.6 | 31.68 | 27.72 | 49.4 |
| 2 | 56.1 | 7.25 | 21.06 | 11.696 | 67.1 |
| 3 | 90 | 9.92 | 13.495 | 1.685 | 95.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.02 | 1.83 | 1.804 / 46.57 | element 1 |
| 2 | 17.159 | 6.77 | air | asphere |
| 3 | 27.092 | 3 | 1.76182 / 26.52 | element 2 |
| 4 | 58.392 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.465 | 7.52 | 1.56873 / 63.16 | element 3, asphere |
| 7 | -17.694 | 1.5 | 1.63636 / 35.37 | element 4 |
| 8 | 114.779 | 4.71 | air |  |
| 9 | -45.604 | 1.88 | 1.7725 / 49.66 | element 5, asphere |
| 10 | -127.683 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.2761 | -1.9169E-05 | -1.2866E-08 | -5.247E-10 | 0 |
| 6 | -0.054 | 5.7808E-06 | 1.0384E-07 | 4.9381E-10 | 8.0171E-12 |
| 9 | 0.6587 | -9.1883E-05 | -4.4647E-07 | -1.4988E-08 | 1.1064E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 49.4 | mm | 0.06 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 56.1 | mm | 0.224 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 67.1 | mm | 0.06 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 95.5 | mm | 0.06 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0023 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
