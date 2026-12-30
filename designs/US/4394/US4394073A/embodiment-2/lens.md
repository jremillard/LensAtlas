# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4394073A/embodiment-2
- source: US4394073A
- example: Second Embodiment in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Compact wide angle lens". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.5705 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.28 | 8.57 | 1.77279 / 49.4 | element 1 |
| 2 | 76.797 | 5.713 | air |  |
| 3 | -203.021 | 2.857 | 1.7847 / 26.1 | element 2 |
| 4 | 42.069 | 4.571 | air |  |
| 5 | 36.999 | 9.998 | 1.62374 / 47 | element 3 |
| 6 | -8133.457 | 9.141 | air |  |
| 7 | 100.449 | 5.428 | 1.8074 / 35.4 | element 4 |
| 8 | -592.361 | 10.284 | air |  |
| 9 | -22.13 | 2.857 | 1.78797 / 47.5 | element 5 |
| 10 | -40.439 | 40.387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Second Embodiment in text.md |
| bf | paraxial focus from the last surface |  | 40.387 | mm | 0.6 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 9 is printed as 22.130 and taken as -22.13, as in the other
  embodiments. Only so do the focal length and the back focal length follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
