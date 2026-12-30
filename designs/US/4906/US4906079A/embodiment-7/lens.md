# Zoom lens, 8 elements, 9.2703 to 26.19 mm, f/2.8

- lens: US4906079A/embodiment-7
- source: US4906079A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2703 to 26.19
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 1
aspheric surface. The focal length is 9.2703 to 26.19 mm at f/2.8. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 9.2703 | 2.8 | 0.6 | 0.8 | 14.379 | 2.493443 |
| 2 | 15.524 | 2.8 | 7.783 | 1.488 | 6.509 | 2.492875 |
| 3 | 26.19 | 2.8 | 13.68 | 0.8 | 1.3 | 2.493033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9151 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 16.0839 | 0.36 | air |  |
| 3 | 17.254 | 4.8 | 1.6968 / 55.52 | element 2 |
| 4 | -3292.7723 | d4 | air |  |
| 5 | 164.4336 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.4875 | 2.4 | air |  |
| 7 | -20.6943 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 29.0038 | d8 | air |  |
| 9 | 18.3911 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -744.3524 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.1728 | 4 | 1.79952 / 42.24 | element 6 |
| 13 | -15.9029 | 0.2 | air |  |
| 14 | -11.6773 | 1.3 | 1.76182 / 26.52 | element 7 |
| 15 | 12.4752 | 2.2149 | air |  |
| 16 | 28.0903 | 4.3 | 1.6968 / 55.52 | element 8, asphere |
| 17 | -11.4342 | 1 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 19 | infinity | 7.9 | 1.51633 / 64.15 |  |
| 20 | infinity | 1 | 1.51633 / 64.15 |  |
| 21 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 22 | infinity | 0.9 | air |  |
| 23 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 24 | infinity | 0.31 | air |  |
| 25 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.6225E-04 | -7.7431E-06 | 6.8322E-07 | -1.8974E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0023 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
