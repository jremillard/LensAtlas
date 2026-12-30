# Camera lens, 4 elements, 50 mm, f/4.5

- lens: US4688906A/lens-table-3
- source: US4688906A
- example: Lens table 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4.5
- half_field_deg: 13.464
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Capitol Records from the patent "Three dimensional reflex lens systems". It has 4
elements with spherical surfaces only. The focal length is 50 mm at f/4.5, with a half field of
13.464 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.247 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.464 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.014 | 1 | 1.4875 / 70.41 | element 1 |
| 2 | 12.77 | 2.385 | air |  |
| 3 | 14.331 | 2.068 | 1.744 / 44.77 | element 2 |
| 4 | 162.2 | 7.744 | air |  |
| 5 | -22.416 | 1 | 1.7552 / 27.58 | element 3 |
| 6 | 20.067 | 1.426 | air |  |
| 7 | 35.94 | 2.07 | 1.744 / 44.77 | element 4 |
| 8 | -17.878 | 0.5 | air |  |
| 9 | infinity | 25.6 | 1.7282 / 28.41 | plate |
| 10 | infinity | 30.57 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Lens table 3 in text.md |
| bf | paraxial focus from the last surface |  | 30.57 | mm | 0.3 | printed | Lens table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is listed in millimeters for the 35 mm film format. The patent prints it a second time
  for a focal length of 100.
- The glass block behind the lens is the prism that places the two pictures of the stereo pair on
  the film, drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
