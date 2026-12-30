# Zoom lens, 6 elements, 10 to 25 mm, f/1.8

- lens: US4810071A/embodiment-2
- source: US4810071A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 1.8
- half_field_deg: 23 to 8.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Variable focal length lens system". It has
6 elements and 1 aspheric surface. The focal length is 10 to 25 mm at f/1.8, with a half field of 23
to 8.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 23 | 1.6 | 25.147 | 8.768317 |
| 2 | 25 | 1.8 | 8.5 | 26.355 | 0.4 | 8.760406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2661 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 19.9259 | 0.24 | air |  |
| 3 | 20.6741 | 5.2 | 1.49216 / 57.5 | element 2 |
| 4 | 376.1796 | d4 | air |  |
| 5 | -50.5185 | 1.4 | 1.49216 / 57.5 | element 3 |
| 6 | 17.3739 | d6 | air |  |
| 7 | 7.3148 | 3 | 1.7725 / 49.66 | element 4 |
| 8 | -45.2515 | 0.8 | air |  |
| 9 | infinity | 1.1 | air | stop |
| 10 | -13.5104 | 1 | 1.80518 / 25.43 | element 5, asphere |
| 11 | 12.6077 | 0.88 | air |  |
| 12 | -7.4657 | 1.6 | 1.7725 / 49.66 | element 6 |
| 13 | -4.6254 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.7969E-03 | -6.8465E-05 | 2.3162E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.025 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
