# Camera lens, 4 elements, 39 mm, f/2.8

- lens: US4768868A/master-lens-3
- source: US4768868A
- example: Master lens ML3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 2.8
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 4 elements with
spherical surfaces only. The focal length is 39 mm at f/2.8, with a half field of 28.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.663 | 4.121 | 1.77279 / 49.4 | element 1 |
| 2 | 27.771 | 1.381 | air |  |
| 3 | -62.774 | 1.559 | 1.71736 / 29.5 | element 2 |
| 4 | 11.975 | 1.002 | air |  |
| 5 | 23.763 | 4.121 | 1.79668 / 45.5 | element 3 |
| 6 | -14.826 | 1.002 | 1.5168 / 64.1 | element 4 |
| 7 | -135.534 | 1 | air |  |
| 8 | infinity | 28.919 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | Master lens ML3 in text.md |
| bf | paraxial focus from the last surface |  | 28.919 | mm | 0.12 | printed | Master lens ML3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
