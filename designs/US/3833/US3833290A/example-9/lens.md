# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3833290A/example-9
- source: US3833290A
- example: Example 9 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.03485 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.91002 | 0.0517 | 1.58893 / 51.39 | element 1 |
| 2 | 0.51913 | 0.5011 | air |  |
| 3 | 0.50438 | 0.133 | 1.7847 / 26.08 | element 2 |
| 4 | 0.41531 | 0.1266 | air |  |
| 5 | 0.97786 | 0.2299 | 1.78831 / 47.37 | element 3 |
| 6 | -0.51913 | 0.1318 | 1.65446 / 33.67 | element 4 |
| 7 | 4.46321 | 0.0697 | air |  |
| 8 | infinity | 0.2222 | 1.62299 / 58.06 | element 5 |
| 9 | 0.49004 | 0.3681 | 1.744 / 44.77 | element 6 |
| 10 | -0.40358 | 0.031 | 1.84666 / 23.82 | element 7 |
| 11 | -0.87148 | 0.3849 | air |  |
| 12 | -0.45932 | 0.0336 | 1.713 / 53.85 | element 8 |
| 13 | -0.92317 | 0.3529 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.3529 | mm | 0.006 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
