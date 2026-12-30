# Miniature camera lens of spherical glass lenses, 0.61 mm, f/4.3, 103 degrees, embodiment 8

- lens: US6903883B2/embodiment-8
- source: US6903883B2
- example: Embodiment 8 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.61347
- f_number: 4.3
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup lens unit and image
pickup device". It has 6 elements with spherical surfaces only. The focal length is 0.61347 mm at
f/4.3, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.7 | element 1 |
| 2 | 1.02 | 0.2 | air |  |
| 3 | infinity | 2.2 | 1.5927 / 35.3 | element 2 |
| 4 | infinity | 0.2 | 1.5927 / 35.3 | element 3 |
| 5 | 0.42 | 1 | 1.883 / 40.7 | element 4 |
| 6 | -0.76 | 0.3 | 1.5927 / 35.3 | element 5 |
| 7 | 57.74 | 1.93 | 1.883 / 40.7 | element 6 |
| 8 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.03 | mm | 0.075 | printed | embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent only says that the aperture is near the image side of the first lens.
- The paraxial image lies 0.032 mm behind the last surface, the image plane at the printed 0.03 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
