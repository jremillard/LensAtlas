# Zoom lens, 6 elements, 10 to 25 mm, f/1.8

- lens: US4810071A/embodiment-3
- source: US4810071A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 1.8
- half_field_deg: 23.5 to 8.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Variable focal length lens system". It has
6 elements and 1 aspheric surface. The focal length is 10 to 25 mm at f/1.8, with a half field of
23.5 to 8.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d12 |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 23.5 | 1.7 | 19.37 | 7.490067 |
| 2 | 25 | 1.8 | 8.5 | 20.663 | 0.4 | 7.505039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.6575 | 1.4 | 1.80518 / 25.43 | element 1 |
| 2 | 14.8305 | 4.7 | 1.60311 / 60.7 | element 2 |
| 3 | 99.5521 | d3 | air |  |
| 4 | -41.0757 | 1.4 | 1.60311 / 60.7 | element 3 |
| 5 | 17.2949 | d5 | air |  |
| 6 | 7.7609 | 2.8 | 1.7725 / 49.66 | element 4 |
| 7 | -33.7841 | 1 | air | asphere |
| 8 | infinity | 1.6444 | air | stop |
| 9 | -18.7585 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 7.4105 | 0.34 | air |  |
| 11 | 36.4353 | 1.7 | 1.7725 / 49.66 | element 6 |
| 12 | -8.8037 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 3.7927E-04 | -1.7027E-06 | 9.4522E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
