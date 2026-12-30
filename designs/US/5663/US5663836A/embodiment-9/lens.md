# Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.64

- lens: US5663836A/embodiment-9
- source: US5663836A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.6 to 7.64
- half_field_deg: 37.65 to 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 6 elements and 4 aspheric surfaces. The focal length is 28 to 70 mm at f/4.6 to
7.64, with a half field of 37.65 to 17.15 degrees. The table gives 3 positions.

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
| 1 | 28 | 4.6 | 37.65 | 29.574 | 34.3 |
| 2 | 44.3 | 5.78 | 25.995 | 13.056 | 47 |
| 3 | 70 | 7.64 | 17.15 | 2.638 | 67.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.754 | 1.8 | 1.79952 / 42.24 | element 1 |
| 2 | 14.17 | 6 | air | asphere |
| 3 | 20.722 | 4 | 1.84666 / 23.78 | element 2 |
| 4 | 32.608 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 14.824 | 5.47 | 1.58913 / 61.18 | element 3, asphere |
| 7 | -21.336 | 1.5 | 1.74077 / 27.79 | element 4 |
| 8 | -110.555 | 7.23 | air |  |
| 9 | -51.819 | 1.8 | 1.6968 / 55.52 | element 5 |
| 10 | -239.289 | 2.56 | air |  |
| 11 | -34.054 | 1.8 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -40.21 | d12 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.364 | 2.234E-06 | 1.5985E-08 | -8.9313E-11 | 0 |
| 6 | 0 | -2.5333E-06 | 2.8475E-08 | -1.114E-09 | 1.4457E-11 |
| 11 | -0.0011 | -3.482E-04 | -2.5868E-06 | 5.1062E-09 | 0 |
| 12 | 0 | -2.1561E-04 | -1.392E-06 | 1.8243E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.3 | mm | 0.06 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47 | mm | 0.06 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.1 | mm | 0.06 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0083 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
