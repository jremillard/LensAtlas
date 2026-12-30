# Miniature camera lens of spherical glass lenses, 2.67 mm, f/2.8, 40 degrees, embodiment 6

- lens: US6903883B2/embodiment-6
- source: US6903883B2
- example: Embodiment 6 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.6663
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup lens unit and image
pickup device". It has 5 elements with spherical surfaces only. The focal length is 2.6663 mm at
f/2.8, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 960 from surface 1.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.924.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53 | 1.34 | 1.8061 / 40.9 | element 1 |
| 2 | 1.15 | 0.35 | air |  |
| 3 | 2.07 | 0.77 | 1.8061 / 40.9 | element 2 |
| 4 | -1.88 | 0.4 | 1.5839 / 30.2 | element 3 |
| 5 | infinity | 0.17 | air |  |
| 6 | infinity | 0.5 | 1.5163 / 64.1 | element 4 |
| 7 | infinity | 0.5 | 1.5163 / 64.1 | element 5 |
| 8 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface, object at the given distance |  | 0.03 | mm | 0.075 | printed | embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent only says that the aperture is near the image side of the first lens.
- The paraxial image lies 0.089 mm behind the last surface, the image plane at the printed 0.03 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
