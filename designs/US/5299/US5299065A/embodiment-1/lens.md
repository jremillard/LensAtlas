# Camera lens, 6 elements, 1 mm, f/1.2

- lens: US5299065A/embodiment-1
- source: US5299065A
- example: Table 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Objective with large aperture ratio".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a half field
of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7, behind the large air space in the middle, as is usual
  for this form (double Gauss). No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5347 | 0.108 | 1.7725 / 49.6 | element 1 |
| 2 | 8.2711 | 0.0115 | air |  |
| 3 | 0.4888 | 0.1877 | 1.7725 / 49.6 | element 2 |
| 4 | 1.6025 | 0.0463 | air |  |
| 5 | 15.578 | 0.0385 | 1.76182 / 26.6 | element 3 |
| 6 | 0.3641 | 0.257 | air |  |
| 7 | 0.7965 | 0.353 | 1.7725 / 49.6 | element 4 |
| 8 | -0.7194 | 0.0999 | air |  |
| 9 | -0.5824 | 0.0385 | 1.76182 / 26.6 | element 5 |
| 10 | -6.8383 | 0.0115 | air |  |
| 11 | 0.6852 | 0.0692 | 1.7725 / 49.6 | element 6 |
| 12 | 0.802 | 0.223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.223 | mm | 0.002 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
