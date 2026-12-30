# Zoom lens, embodiment 3

- lens: US5760966A/embodiment-3
- source: US5760966A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.13 to 93.28
- f_number: 1.69 to 3.4
- half_field_deg: 31 to 1.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 1
aspheric surface. The focal length is 4.13 to 93.28 mm at f/1.69 to 3.4, with a half field of 31 to
1.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.13 | 1.69 | 31 | 0.5 | 31.38 | 1.88 | 8 | 4.430331 |
| 2 | 16.48 | not given | not given | 18.18 | 13.7 | 5.35 | 4.53 | 4.454247 |
| 3 | 93.28 | 3.4 | 1.35 | 29.93 | 1.95 | 1.55 | 8.33 | 4.507503 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.278 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 29.854 | 4.45 | 1.62299 / 58.1 | element 2 |
| 3 | -797.426 | 0.1 | air |  |
| 4 | 30.864 | 3.05 | 1.62299 / 58.1 | element 3 |
| 5 | 104.568 | d5 | air |  |
| 6 | 34.965 | 0.62 | 1.72 / 50.3 | element 4 |
| 7 | 8.71 | 2.63 | air |  |
| 8 | -11.489 | 0.6 | 1.72 / 50.3 | element 5 |
| 9 | 7.146 | 2.54 | 1.78471 / 25.7 | element 6 |
| 10 | 35.974 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 16.897 | 3.75 | 1.497 / 81.6 | element 7 |
| 13 | -11.908 | 0.85 | 1.78471 / 25.7 | element 8 |
| 14 | -19.448 | 0.1 | air |  |
| 15 | 16.81285 | 2.75 | 1.58913 / 61.2 | element 9, asphere |
| 16 | -36.295 | d16 | air |  |
| 17 | -46.557 | 0.6 | 1.62041 / 60.3 | element 10 |
| 18 | 12.451 | d18 | air |  |
| 19 | 29.01 | 1.7 | 1.6485 / 53 | element 11 |
| 20 | -18.719 | 0.1 | air |  |
| 21 | 34.902 | 0.55 | 1.8061 / 40.7 | element 12 |
| 22 | 6.715 | 0.26 | air |  |
| 23 | 7.923 | 2.15 | 1.5924 / 68.3 | element 13 |
| 24 | -30.544 | 1 | air |  |
| 25 | infinity | 3.69 | 1.51633 / 64 | filter |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -4.797077 | 2.349963E-05 | -9.871715E-07 | 2.685512E-09 | -2.003012E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.13 | mm | 0.0165 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 93.28 | mm | 0.7 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surface, C. Its radius here is 1/C. The K of the
  formula of the patent is 1 for a sphere, so K here is one less.
- The far focal length comes out 0.6 percent smaller than printed. The near one agrees and the image
  stays in one plane at all positions, so this is taken as rounding of the printed spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
