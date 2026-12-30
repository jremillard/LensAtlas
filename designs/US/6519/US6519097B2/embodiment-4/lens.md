# Camera lens, 6 elements, 100 mm, f/2.9

- lens: US6519097B2/embodiment-4
- source: US6519097B2
- example: Table 4, Embodiment 4 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 23.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Gaussian lens for photography". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 23.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.5391 | 5.5083 | 1.7433 / 49.3 | element 1 |
| 2 | 101.1445 | 0.9254 | air |  |
| 3 | 34.389 | 6.9405 | 1.5168 / 64.1 | element 2 |
| 4 | 139.3735 | 0.7271 | air |  |
| 5 | 112.7184 | 2.5779 | 1.57501 / 41.5 | element 3 |
| 6 | 23.2344 | 14.6888 | air |  |
| 7 | infinity | 12.2407 | air | stop |
| 8 | -27.2312 | 3.2389 | 1.69895 / 30.1 | element 4 |
| 9 | -288.4567 | 0.2498 | air |  |
| 10 | -202.348 | 9.1805 | 1.7725 / 49.6 | element 5 |
| 11 | -40.7779 | 0.2448 | air |  |
| 12 | -402.7674 | 8.5685 | 1.7725 / 49.6 | element 6 |
| 13 | -55.7645 | 76.305 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 4, Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 76.305 | mm | 0.6 | printed | Table 4, Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
