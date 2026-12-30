# Zoom lens for compact cameras, 2 elements, 29 to 40 mm, f/10.8 to 12.8

- lens: US5657167A/embodiment-2
- source: US5657167A
- example: Table 2 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 40
- f_number: 10.8 to 12.8
- half_field_deg: 36.7 to 28.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Fuji Photo Optical Co., Ltd. from the patent "Focal length
changeable lens system". It has 2 elements and 2 aspheric surfaces. The focal length is 29 to 40 mm
at f/10.8 to 12.8, with a half field of 36.7 to 28.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent. The text says so for the first embodiment.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 29 | 10.8 | 36.7 | 7.145 | 29.73 |
| 2 | 40 | 12.8 | 28.4 | 1.5 | 35.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.334 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 6.81518 | d2 | air |  |
| 3 | 3.50201 | 1.6 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 5.025 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.321104 | -1.7274E-03 | -1.0561E-03 | 3.8793E-04 | -8.6029E-05 |
| 4 | 6.89391 | 2.2077E-04 | -4.9381E-03 | 3.1032E-03 | -7.868E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 29.73 | mm | 0.174 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.38 | mm | 0.24 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is taken as printed: only so the pictures are sharp.
- The radius of surface 2 is missing in the text. 6.8152 was calculated from the printed focal
  length of the front lens, -34.06.
- The far back focus is printed as 36.38. It is a misprint for 35.38: only this agrees with the
  printed total length of 39.98 and with the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
