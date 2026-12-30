# Camera lens, 5 elements, 1 mm, f/5.6

- lens: US4545652A/appendix-1f
- source: US4545652A
- example: Appendix 1f in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by ? from the patent "Flat field lenses". It has 5 elements with spherical surfaces
only. The focal length is 1 mm at f/5.6, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3726 | 0.0423 | 1.694 / 54.5 | element 1 |
| 2 | -0.5476 | 0.0159 | 1.5848 / 40.6 | element 2 |
| 3 | 1.2182 | 0.07 | air |  |
| 4 | infinity | 0.0155 | air | stop |
| 5 | -0.4129 | 0.0129 | 1.551 / 45.5 | element 3 |
| 6 | 0.3471 | 0.0704 | air |  |
| 7 | -15.4561 | 0.0159 | 1.5848 / 40.6 | element 4 |
| 8 | 0.3748 | 0.0358 | 1.694 / 54.5 | element 5 |
| 9 | -0.3983 | 0.8594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Appendix 1f in text.md |
| bf | paraxial focus from the last surface |  | 0.8594 | mm | 0.006 | printed | Appendix 1f in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
