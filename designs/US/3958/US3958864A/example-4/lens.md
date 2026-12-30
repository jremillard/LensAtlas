# Camera lens, 8 elements, 1 mm, f/2.1

- lens: US3958864A/example-4
- source: US3958864A
- example: Example 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0731 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8875 | 0.0558 | 1.623 | element 1 |
| 2 | 0.7626 | 0.3876 | air |  |
| 3 | -2.4 | 0.4348 | 1.645 | element 2 |
| 4 | -1.6645 | 0.01 | air |  |
| 5 | 0.8518 | 0.062 | 1.744 | element 3 |
| 6 | 0.61 | 0.3232 | air |  |
| 7 | 0.8942 | 0.5194 | 1.744 | element 4 |
| 8 | -0.707 | 0.1008 | 1.669 | element 5 |
| 9 | -2.3013 | 0.1462 | air |  |
| 10 | -0.9297 | 0.0421 | 1.847 | element 6 |
| 11 | 1.3678 | 0.0692 | air |  |
| 12 | -2.8018 | 0.0967 | 1.732 | element 7 |
| 13 | -0.8018 | 0.0033 | air |  |
| 14 | 148.81 | 0.131 | 1.742 | element 8 |
| 15 | -1.175335 | 1.2587 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.2587 | mm | 0.006 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
