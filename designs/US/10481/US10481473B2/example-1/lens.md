# Relay lens, 5 elements, 230.8 mm, f/2.1

- lens: US10481473B2/example-1
- source: US10481473B2
- example: Example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 230.8
- f_number: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from the patent "Image projection apparatus". It has 5 elements with spherical
surfaces only. The focal length is 230.8 mm at f/2.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 139 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12 | 1.78 / 40.1 |  |
| 2 | -108.81 | 10 | air |  |
| 3 | 161.94 | 18 | 1.673 / 56.3 |  |
| 4 | -74.94 | 4 | 1.801 / 25.6 |  |
| 5 | 1220.05 | 57 | air |  |
| 6 | infinity | 84 | air | stop |
| 7 | 143.44 | 8 | 1.532 / 63.0 |  |
| 8 | -776.53 | 0.1 | air |  |
| 9 | 68.96 | 10 | 1.581 / 60.1 |  |
| 10 | 162.53 | 51.1 | air |  |
| 11 | infinity | 19.5 | 1.805 / 25.4 | plane plate |
| 12 | infinity | 4.3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 230.8 | mm | 2.31 | printed | Table 1 |
| m | magnification, absolute value |  | 0.84 |  | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This lens makes an image of one light modulator (20.48 x 15.36 mm) on a second one (15.36 x 9.6
  mm) in a projector with two modulators one after the other. The table counts the first modulator
  as surface 1 and has no surface 12.
- All radii have the opposite sign in the table. As printed the front group and the rear group would
  both be negative and no image would arise. With all signs reversed the focal length and the image
  agree with the printed ones, so the patent uses the opposite sign rule.
- The table was read by an AI from the text of the patent and traced before it was taken.
