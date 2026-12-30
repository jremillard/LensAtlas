# Zoom lens for compact cameras, 2 elements, 29 to 50 mm, f/10.5 to 13.9

- lens: US5657167A/embodiment-3
- source: US5657167A
- example: Table 3 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 50
- f_number: 10.5 to 13.9
- half_field_deg: 36.7 to 23.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Fuji Photo Optical Co., Ltd. from the patent "Focal length
changeable lens system". It has 2 elements and 2 aspheric surfaces. The focal length is 29 to 50 mm
at f/10.5 to 13.9, with a half field of 36.7 to 23.39 degrees. The table gives 2 positions.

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
| 1 | 29 | 10.5 | 36.7 | 14.784 | 34.13 |
| 2 | 50 | 13.9 | 23.39 | 2.965 | 45.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.897 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 10.829 | d2 | air |  |
| 3 | 4.251 | 2.18 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 5.926 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.71963 | -1.1754E-04 | -1.5626E-04 | 3.1067E-05 | -3.4405E-06 |
| 4 | 6.22969 | 1.0477E-03 | -2.5865E-03 | 1.08E-03 | -1.8036E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.13 | mm | 0.174 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.95 | mm | 0.3 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is taken as printed: only so the pictures are sharp.
- The radius of surface 2 is printed as 10.289. With 10.829 (two digits swapped) the printed focal
  length of the front lens, -38.08, and the focal lengths and back focal lengths of both settings
  follow. It is corrected here.
- The curvature of surface 3 is printed as 0.25524; the printed radius of 4.251 belongs to 0.23524
  and is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
