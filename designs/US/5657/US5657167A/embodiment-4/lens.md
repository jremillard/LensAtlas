# Zoom lens for compact cameras, 2 elements, 21 to 35 mm, f/8.5 to 11.5

- lens: US5657167A/embodiment-4
- source: US5657167A
- example: Table 4 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21 to 35
- f_number: 8.5 to 11.5
- half_field_deg: 45.85 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Fuji Photo Optical Co., Ltd. from the patent "Focal length
changeable lens system". It has 2 elements and 2 aspheric surfaces. The focal length is 21 to 35 mm
at f/8.5 to 11.5, with a half field of 45.85 to 31.7 degrees. The table gives 2 positions.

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
| 1 | 21 | 8.5 | 45.85 | 12.185 | 24.01 |
| 2 | 35 | 11.5 | 31.7 | 3.926 | 32.26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.63 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 10.795 | d2 | air |  |
| 3 | 4.68494 | 3.89 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 8.431 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.42394 | -4.4172E-04 | 1.5673E-04 | -1.864E-05 | 9.8417E-07 |
| 4 | 3.2616 | -5.7294E-04 | 2.4544E-03 | -1.2136E-03 | 2.3318E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21 | mm | 0.084 | printed | Table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 24.01 | mm | 0.126 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.26 | mm | 0.21 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is taken as printed: only so the pictures are sharp.
- Claim 13 prints the radius of surface 3 as 4.865. The curvature in the table, 0.21345, gives
  4.685, and only this gives the printed focal lengths.
- Doubtful: the conic constant of surface 3, printed 0.42394. The picture is not sharp with it, but
  would be at both settings with 0.02394. The printed number stands here.
- The table was read by an AI from the text of the patent and traced before it was taken.
