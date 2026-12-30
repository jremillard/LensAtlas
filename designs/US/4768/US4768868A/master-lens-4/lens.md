# Camera lens, 4 elements, 39 mm, f/3.5

- lens: US4768868A/master-lens-4
- source: US4768868A
- example: Master lens ML4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 3.5
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 4 elements with
spherical surfaces only. The focal length is 39 mm at f/3.5, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.176 | 3.9 | 1.76684 / 46.8 | element 1 |
| 2 | 21.57 | 1.3 | air |  |
| 3 | -47.802 | 1.4 | 1.69895 / 30.1 | element 2 |
| 4 | 11.9 | 0.8 | air |  |
| 5 | 20.732 | 4.2 | 1.78797 / 47.5 | element 3 |
| 6 | -14.495 | 1.1 | 1.5168 / 64.1 | element 4 |
| 7 | -70.487 | 1 | air |  |
| 8 | infinity | 30.134 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | Master lens ML4 in text.md |
| bf | paraxial focus from the last surface |  | 30.134 | mm | 0.12 | printed | Master lens ML4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
