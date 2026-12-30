# Zoom lens for compact cameras, 2 elements, 26 to 35 mm, f/9.6 to 11.3

- lens: US5657167A/embodiment-5
- source: US5657167A
- example: Table 5 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26 to 35
- f_number: 9.6 to 11.3
- half_field_deg: 39.75 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Fuji Photo Optical Co., Ltd. from the patent "Focal length
changeable lens system". It has 2 elements and 2 aspheric surfaces. The focal length is 26 to 35 mm
at f/9.6 to 11.3, with a half field of 39.75 to 31.7 degrees. The table gives 2 positions.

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
| 1 | 26 | 9.6 | 39.75 | 10.088 | 29.03 |
| 2 | 35 | 11.3 | 31.7 | 4.91 | 34.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.844 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 9.49971 | d2 | air |  |
| 3 | 3.82599 | 2.19 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 5.631 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.66479 | -1.5711E-03 | 3.1481E-04 | -6.7218E-05 | 2.498E-06 |
| 4 | 3.37955 | -9.3307E-04 | 2.5584E-03 | -8.9512E-04 | 1.3618E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | Table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 29.03 | mm | 0.156 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.21 | mm | 0.21 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is taken as printed: only so the pictures are sharp.
- The radius of surface 2 is missing in the text. 9.4997 was calculated from the printed focal
  length of the front lens, -30.17.
- The table was read by an AI from the text of the patent and traced before it was taken.
