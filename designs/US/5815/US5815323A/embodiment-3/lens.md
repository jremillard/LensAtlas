# Zoom lens, 14 elements, 5.97 to 56.8 mm, f/0.9 to 1.2

- lens: US5815323A/embodiment-3
- source: US5815323A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 56.8
- f_number: 0.9 to 1.2
- half_field_deg: 28.1 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical zoom lens
system". It has 14 elements and 1 aspheric surface. The focal length is 5.97 to 56.8 mm at f/0.9 to
1.2, with a half field of 28.1 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 0.9 | 28.1 | 1 | 34.3 | 3.13 | 0 |
| 2 | 18.41 | 0.9 | 8.9 | 22.39 | 8.48 | 7.56 | 0 |
| 3 | 56.8 | 1.2 | 2.9 | 33.39 | 4.23 | 0.8 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.143 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 45.488 | 11 | 1.60311 / 60.7 | element 2 |
| 3 | -286.279 | 0.1 | air |  |
| 4 | 45.18 | 5.7 | 1.7725 / 49.6 | element 3 |
| 5 | 178.536 | d5 | air |  |
| 6 | 87.668 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 15.4 | 5.08 | air |  |
| 8 | -20.714 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 16.928 | 3.7 | 1.84666 / 23.8 | element 6 |
| 10 | -395.12 | d10 | air |  |
| 11 | -26.889 | 1.5 | 1.72916 / 54.7 | element 7 |
| 12 | -180.438 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | 138.372 | 5.4 | 1.6968 / 55.5 | element 8 |
| 17 | -27.374 | 0.1 | air |  |
| 18 | 30.972 | 4.3 | 1.48749 / 70.2 | element 9 |
| 19 | -2288.686 | 3.25 | air |  |
| 20 | -26.058 | 1.7 | 1.84666 / 23.8 | element 10 |
| 21 | -61.063 | 7.59 | air |  |
| 22 | 29.575 | 4.7 | 1.58913 / 61.2 | element 11 |
| 23 | -296.899 | 0.1 | air |  |
| 24 | 16.37 | 4.6 | 1.48749 / 70.2 | element 12 |
| 25 | 30.245 | 4.08 | air |  |
| 26 | 20.774 | 1.4 | 1.84666 / 23.8 | element 13 |
| 27 | 10.099 | 1.37 | air | asphere |
| 28 | 15.41 | 5.7 | 1.6968 / 55.5 | element 14 |
| 29 | -49.051 | 4.92 | air |  |
| 30 | infinity | 5.7 | 1.49782 / 66.8 | cover plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | 3.9268E-05 | 6.5465E-08 | -7.1951E-10 | 5.7682E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 18.41 | mm | 0.0736 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 56.8 | mm | 0.227 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
