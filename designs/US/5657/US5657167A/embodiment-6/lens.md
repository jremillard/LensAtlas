# Zoom lens for compact cameras, 2 elements, 26 to 45 mm, f/10.2 to 13.8

- lens: US5657167A/embodiment-6
- source: US5657167A
- example: Table 6 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26 to 45
- f_number: 10.2 to 13.8
- half_field_deg: 39.75 to 25.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Fuji Photo Optical Co., Ltd. from the patent "Focal length
changeable lens system". It has 2 elements and 4 aspheric surfaces. The focal length is 26 to 45 mm
at f/10.2 to 13.8, with a half field of 39.75 to 25.67 degrees. The table gives 2 positions.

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
| 1 | 26 | 10.2 | 39.75 | 12.903 | 30.64 |
| 2 | 45 | 13.8 | 25.67 | 2.252 | 41.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.145 | 1.5 | 1.49116 / 57.6 | element 1, asphere |
| 2 | 10.035 | d2 | air | asphere |
| 3 | 4.178 | 2.05 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 6.293 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.99254 | -2.5967E-05 | -1.4618E-07 | 0 | 0 |
| 2 | -0.142 | 1.0446E-04 | -1.2485E-06 | -1.2131E-09 | 0 |
| 3 | 1.31359 | -1.0346E-03 | -1.478E-04 | -3.9414E-07 | -4.91361E-06 |
| 4 | 6.26253 | 1.6919E-03 | -2.4803E-03 | 1.4261E-03 | -2.6586E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | Table 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 30.64 | mm | 0.156 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Table 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.29 | mm | 0.27 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is taken as printed: only so the pictures are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
