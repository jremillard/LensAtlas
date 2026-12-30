# Camera lens, 4 elements, 46.5 mm, f/2.8

- lens: US4768868A/master-lens-6
- source: US4768868A
- example: Master lens ML6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.5
- f_number: 2.8
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 4 elements with
spherical surfaces only. The focal length is 46.5 mm at f/2.8, with a half field of 25.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18 | 4.6 | 1.713 / 54 | element 1 |
| 2 | 190.7 | 2.7 | air |  |
| 3 | -38.79 | 0.75 | 1.62004 / 36.3 | element 2 |
| 4 | 15.9 | 3 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 2000 | 0.9 | 1.58215 / 42 | element 3 |
| 7 | 18.8 | 4.9 | 1.72 / 50.3 | element 4 |
| 8 | -26.27 | 37.934 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.5 | mm | 0.186 | printed | Master lens ML6 in text.md |
| bf | paraxial focus from the last surface |  | 37.934 | mm | 0.12 | printed | Master lens ML6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
