# Camera lens, 3 elements, 39 mm, f/3.5

- lens: US4768868A/master-lens-5
- source: US4768868A
- example: Master lens ML5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 3.5
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 3 elements with
spherical surfaces only. The focal length is 39 mm at f/3.5, with a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.866 | 5.7 | 1.80411 / 46.4 | element 1 |
| 2 | 34.197 | 1.5 | air |  |
| 3 | -37.862 | 1.5 | 1.74 / 28.3 | element 2 |
| 4 | 15.883 | 2.1 | air |  |
| 5 | 42.799 | 2.4 | 1.84042 / 43.3 | element 3 |
| 6 | -25.641 | 1 | air |  |
| 7 | infinity | 30.028 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | Master lens ML5 in text.md |
| bf | paraxial focus from the last surface |  | 30.028 | mm | 0.12 | printed | Master lens ML5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
