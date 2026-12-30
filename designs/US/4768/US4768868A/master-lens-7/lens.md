# Camera lens, 4 elements, 36 mm, f/2.85

- lens: US4768868A/master-lens-7
- source: US4768868A
- example: Master lens ML7 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 2.85
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 4 elements with
spherical surfaces only. The focal length is 36 mm at f/2.85, with a half field of 30.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.998 | 4.2 | 1.74443 / 49.53 | element 1 |
| 2 | 24.47 | 1.287 | air |  |
| 3 | -49.596 | 1.4 | 1.71736 / 29.48 | element 2 |
| 4 | 11.502 | 0.824 | air |  |
| 5 | 20.543 | 4.5 | 1.79668 / 45.42 | element 3 |
| 6 | -13.936 | 0.9 | 1.5168 / 64.12 | element 4 |
| 7 | -77.687 | 1 | air |  |
| 8 | infinity | 26.852 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | Master lens ML7 in text.md |
| bf | paraxial focus from the last surface |  | 26.852 | mm | 0.12 | printed | Master lens ML7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
