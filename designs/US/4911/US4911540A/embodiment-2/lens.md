# Zoom lens, 7 elements, 10 to 25 mm, f/2.7

- lens: US4911540A/embodiment-2
- source: US4911540A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 2.7
- half_field_deg: 22.9 to 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 1
aspheric surface. The focal length is 10 to 25 mm at f/2.7, with a half field of 22.9 to 9.5
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 0.8 | 16.598 | 0.001460184 |
| 2 | 16 | 2.7 | not given | 8.928 | 1.804 | 7.267 | 0.001301788 |
| 3 | 25 | 2.7 | 9.5 | 15.898 | 0.8 | 1.3 | 0.001567866 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1543 | 3.1 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 86.9196 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 12.745 | 2.1 | air |  |
| 5 | -26.6629 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 34.5407 | d6 | air |  |
| 7 | 28.6157 | 1.8 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.7294 | 5 | 1.7725 / 49.66 | element 5 |
| 11 | -16.2366 | 0.25 | air |  |
| 12 | -11.4257 | 1 | 1.78472 / 25.68 | element 6 |
| 13 | 11.4257 | 4.8589 | air |  |
| 14 | 28.2322 | 4 | 1.7859 / 44.18 | element 7, asphere |
| 15 | -13.3153 | 4 | air |  |
| 16 | infinity | 9.4 | 1.51633 / 64.15 | plane plate |
| 17 | infinity | 5.1 | 1.54771 / 62.83 | plane plate |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.15 | plane plate |
| 20 | infinity | 0.31 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 | plane plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | -1.0746E-04 | -9.7956E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.149 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.239 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.373 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 16; the table gives 15.80 mm. The three spaces add up to the
  same length at all positions and the image stays in place, so the printed number is rounded.
- Radius 11 is printed with a comma, "-16,2366".
- The plane plates behind the last lens are the parts in front of the sensor. The image lies 0.00 mm
  behind the last face.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
