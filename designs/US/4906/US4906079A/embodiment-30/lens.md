# Zoom lens, 9 elements, 9 to 54.01 mm, f/2.8

- lens: US4906079A/embodiment-30
- source: US4906079A
- example: Embodiment 30 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54.01
- f_number: 2.8
- half_field_deg: 25 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 1
aspheric surface. The focal length is 9 to 54.01 mm at f/2.8, with a half field of 25 to 4.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 1.486 | 9.199 | 36.03 | 0.198808 |
| 2 | 22.005 | 2.8 | not given | 24.028 | 13.84 | 8.848 | 0.1969279 |
| 3 | 54.01 | 2.8 | 4.4 | 36.755 | 3.265 | 6.694 | 0.1889027 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.7559 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 53.123 | 6.8798 | 1.56965 / 49.33 | element 2 |
| 3 | -159.5377 | 0.1525 | air |  |
| 4 | 40.0188 | 3.75 | 1.6935 / 53.23 | element 3 |
| 5 | 110.2089 | d5 | air |  |
| 6 | 64.7382 | 0.7001 | 1.883 / 40.78 | element 4 |
| 7 | 16.7474 | 5.4998 | air |  |
| 8 | -20.8535 | 2.4046 | 1.6968 / 55.52 | element 5 |
| 9 | -378.9036 | d9 | air |  |
| 10 | -69.3141 | 2 | 1.84666 / 23.78 | element 6 |
| 11 | -35.6896 | d11 | air |  |
| 12 | infinity | 3.4528 | air | stop |
| 13 | 8.7239 | 7.2235 | 1.7495 / 35.27 | element 7 |
| 14 | -42.6034 | 0.4864 | air |  |
| 15 | -19.0714 | 0.32 | 1.84666 / 23.78 | element 8 |
| 16 | 7.2279 | 1.5491 | air |  |
| 17 | 8.3551 | 2.2 | 1.60311 / 60.7 | element 9 |
| 18 | -57.2729 | 0.438 | air | asphere |
| 19 | infinity | 23.819 | 1.51633 / 64.15 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | -82.1789 | 2.8241E-04 | 9.7555E-06 | -1.2876E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 30 in text.md |
| f_3 | focal length | position 3 | 54.01 | mm | 0.216 | printed | Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
