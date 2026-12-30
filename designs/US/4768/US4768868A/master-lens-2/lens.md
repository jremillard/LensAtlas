# Camera lens, 5 elements, 35 mm, f/2.8

- lens: US4768868A/master-lens-2
- source: US4768868A
- example: Master lens ML2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 5 elements with
spherical surfaces only. The focal length is 35 mm at f/2.8, with a half field of 31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.17 | 2 | 1.713 / 54 | element 1 |
| 2 | 16.326 | 0.2 | air |  |
| 3 | 13.504 | 1.8 | 1.77279 / 49.4 | element 2 |
| 4 | 25.286 | 0.85 | air |  |
| 5 | -92.354 | 0.9 | 1.68893 / 31.1 | element 3 |
| 6 | 9.841 | 1.5 | air |  |
| 7 | 29.228 | 3 | 1.77279 / 49.4 | element 4 |
| 8 | -11.082 | 0.8 | 1.62041 / 60.4 | element 5 |
| 9 | -67.304 | 0.9 | air |  |
| 10 | infinity | 25.809 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Master lens ML2 in text.md |
| bf | paraxial focus from the last surface |  | 25.809 | mm | 0.12 | printed | Master lens ML2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives this lens as the camera lens in front of its rear conversion lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
