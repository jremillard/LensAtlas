# Camera lens, 9 elements, 1 mm, f/2.9

- lens: US3958864A/example-22
- source: US3958864A
- example: Example 22 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.9,
with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.053292 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.65457 | 0.062195 | 1.63408 | element 1 |
| 2 | 0.67164 | 0.403965 | air |  |
| 3 | -3.40474 | 0.30344 | 1.66735 | element 2 |
| 4 | -1.85987 | 0.055437 | air |  |
| 5 | 1.33577 | 0.039787 | 1.47624 | element 3 |
| 6 | 0.49478 | 0.227711 | air |  |
| 7 | 0.85798 | 0.079477 | 1.74265 | element 4 |
| 8 | 3.45524 | 0.14773 | air |  |
| 9 | 1.65951 | 0.240255 | 1.67291 | element 5 |
| 10 | -1.00365 | 0.106584 | air |  |
| 11 | -0.81464 | 0.087768 | 1.46415 | element 6 |
| 12 | 1.17984 | 0.053185 | air |  |
| 13 | -1.89577 | 0.036428 | 1.80292 | element 7 |
| 14 | 0.8152 | 0.130001 | 1.47489 | element 8 |
| 15 | -0.67026 | 0.002175 | air |  |
| 16 | -16.32765 | 0.07437 | 1.74334 | element 9 |
| 17 | -1.19479 | 1.3529 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 22 in text.md |
| bf | paraxial focus from the last surface |  | 1.3529 | mm | 0.006 | printed | Example 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d4a (surface 7) is printed as 0.79477. Used: 0.079477. Radius R7 (surface 16) is
  printed as -6.32765. Used: -16.32765, one digit lost. With both the focal length is 1.0000 and the
  image distance is the printed one.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
