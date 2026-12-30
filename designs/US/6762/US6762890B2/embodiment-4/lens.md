# Camera lens, 4 elements, 6.88 mm, f/3.5

- lens: US6762890B2/embodiment-4
- source: US6762890B2
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.88
- f_number: 3.5
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 3 aspheric surfaces. The focal length is 6.88 mm at f/3.5, with a half field of 27.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.822 | 0.6 | 1.56865 / 58.6 | element 1, asphere |
| 2 | 3.5 | 0.45 | air | asphere |
| 3 | infinity | 1.082 | air | stop |
| 4 | 4.963 | 1.925 | 1.883 / 40.8 | element 2 |
| 5 | -4.963 | 0.431 | air |  |
| 6 | -3.5 | 0.5 | 1.76182 / 26.5 | element 3 |
| 7 | 5.822 | 0.213 | air |  |
| 8 | 35.772 | 1.7 | 1.56865 / 58.6 | element 4 |
| 9 | -2.981 | 6.679 | air | asphere |
| 10 | infinity | 1.3 | 1.5168 / 64.2 | plate |
| 11 | infinity | 0.008223419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.8592 | 5.09878E-03 | -4.71739E-04 | 1.08829E-05 | 8.21771E-08 |
| 2 | 1.42457 | 4.00232E-03 | 2.86865E-04 | -2.53512E-07 | 6.94331E-09 |
| 9 | -1.025531 | -2.56371E-03 | -1.88366E-04 | 4.7528E-06 | -1.95777E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.88 | mm | 0.0275 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1 + K; 1 has been taken away here.
- The picture lies on the back of the cover glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
