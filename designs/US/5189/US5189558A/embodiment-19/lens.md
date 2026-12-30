# Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.8 to 2.4

- lens: US5189558A/embodiment-19
- source: US5189558A
- example: Embodiment 19 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.8 to 2.4
- half_field_deg: 25.2 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 1 aspheric surface. The focal length is 6.7 to 50.44 mm at f/1.8 to
2.4, with a half field of 25.2 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by P = 1 + K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.8 | 25.2 | 1 | 17.978 | 6.53 | 2.747 | 1.26025 |
| 2 | 18.38 | not given | not given | 10.876 | 8.103 | 3.723 | 5.555 | 1.259276 |
| 3 | 50.44 | 2.4 | 3.6 | 17.778 | 1.2 | 7.277 | 2 | 1.260984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7901 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.2327 | 6.17 | 1.60311 / 60.7 | element 2 |
| 3 | -96.6864 | 0.15 | air |  |
| 4 | 18.6501 | 2.59 | 1.60311 / 60.7 | element 3 |
| 5 | 31.359 | d5 | air |  |
| 6 | 27.2301 | 0.9 | 1.65844 / 50.86 | element 4 |
| 7 | 6.9714 | 3.5 | air |  |
| 8 | -9.1811 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 9.1811 | 2.3 | 1.80518 / 25.43 | element 6 |
| 10 | 65.7228 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 7.3212 | 5.453 | 1.58913 / 60.97 | element 7, asphere |
| 13 | -18.0242 | 0.15 | air |  |
| 14 | 11.8864 | 0.8 | 1.84666 / 23.78 | element 8 |
| 15 | 5.6861 | d15 | air |  |
| 16 | 9.4173 | 2.7 | 1.56873 / 63.16 | element 9 |
| 17 | 297.2498 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 | filter or cover plate |
| 19 | infinity | 4.4 | 1.54771 / 62.83 | filter or cover plate |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.4224E-04 | -1.7987E-06 | -1.1666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.21 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 52 | mm | 1.6 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head prints f = 6.5 to 52. The table gives 6.700, 18.38 and 50.44, the values of the other
  examples; they are used here. The tolerance is
  wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
