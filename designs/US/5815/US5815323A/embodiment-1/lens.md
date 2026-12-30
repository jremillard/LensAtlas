# Zoom lens, 14 elements, 5.98 to 56.38 mm, f/0.9 to 1.2

- lens: US5815323A/embodiment-1
- source: US5815323A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 56.38
- f_number: 0.9 to 1.2
- half_field_deg: 27.9 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical zoom lens
system". It has 14 elements and 1 aspheric surface. The focal length is 5.98 to 56.38 mm at f/0.9 to
1.2, with a half field of 27.9 to 2.9 degrees. The table gives 3 positions.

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
| 1 | 5.98 | 0.9 | 27.9 | 1 | 34.29 | 3.13 | 0 |
| 2 | 18.37 | 0.9 | 8.9 | 22.39 | 8.48 | 7.55 | 0 |
| 3 | 56.38 | 1.2 | 2.9 | 33.4 | 4.2 | 0.82 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.5 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 44.435 | 11 | 1.60311 / 60.7 | element 2 |
| 3 | -237.774 | 0.1 | air |  |
| 4 | 46.311 | 5.7 | 1.7725 / 49.6 | element 3 |
| 5 | 206.715 | d5 | air |  |
| 6 | 94.86 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 15.117 | 5.08 | air |  |
| 8 | -19.75 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 15.142 | 3.7 | 1.84666 / 23.8 | element 6 |
| 10 | -176.7 | d10 | air |  |
| 11 | -25.97 | 1.5 | 1.72916 / 54.7 | element 7 |
| 12 | -140.152 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | 116.842 | 5.4 | 1.6968 / 55.5 | element 8 |
| 17 | -29.25 | 0.1 | air |  |
| 18 | 29.92 | 4.3 | 1.48749 / 70.2 | element 9 |
| 19 | infinity | 3.25 | air |  |
| 20 | -27.188 | 1.7 | 1.84666 / 23.8 | element 10 |
| 21 | -69.476 | 7.59 | air |  |
| 22 | 31.342 | 4.7 | 1.58913 / 61.2 | element 11 |
| 23 | -210 | 0.1 | air |  |
| 24 | 16.16 | 4.6 | 1.48749 / 70.2 | element 12 |
| 25 | 32.648 | 4.08 | air |  |
| 26 | 22.419 | 1.4 | 1.84666 / 23.8 | element 13 |
| 27 | 10 | 1.37 | air |  |
| 28 | 13.765 | 5.7 | 1.66625 / 55.2 | element 14, asphere |
| 29 | -51.786 | 5.21 | air |  |
| 30 | infinity | 5.7 | 1.49782 / 66.8 | cover plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | -3.913E-05 | -4.109E-07 | 4.183E-09 | -3.552E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 18.37 | mm | 0.0735 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 56.38 | mm | 0.226 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
