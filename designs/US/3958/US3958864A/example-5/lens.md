# Camera lens, 8 elements, 1 mm, f/2.07

- lens: US3958864A/example-5
- source: US3958864A
- example: Example 5 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.07
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.07,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.117125 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8588 | 0.0566 | 1.623 | element 1 |
| 2 | 0.8055 | 0.3646 | air |  |
| 3 | -2.7587 | 0.553 | 1.644 | element 2 |
| 4 | -2.0255 | 0.0034 | air |  |
| 5 | 0.8573 | 0.0601 | 1.784 | element 3 |
| 6 | 0.6001 | 0.3053 | air |  |
| 7 | 0.9508 | 0.4842 | 1.744 | element 4 |
| 8 | -0.7125 | 0.0775 | 1.664 | element 5 |
| 9 | -2.5621 | 0.23425 | air |  |
| 10 | -0.9797 | 0.0434 | 1.847 | element 6 |
| 11 | 1.5456 | 0.0664 | air |  |
| 12 | -3.037 | 0.1024 | 1.727 | element 7 |
| 13 | -0.7763 | 0.0057 | air |  |
| 14 | 63.57 | 0.1201 | 1.776 | element 8 |
| 15 | -1.326092 | 1.2586 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.2586 | mm | 0.006 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
