# Miniature camera lens of spherical glass lenses, 1.36 mm, f/3, 90 degrees, embodiment 5

- lens: US6903883B2/embodiment-5
- source: US6903883B2
- example: Embodiment 5 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.3641
- f_number: 3
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup lens unit and image
pickup device". It has 6 elements with spherical surfaces only. The focal length is 1.3641 mm at
f/3, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.924.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.32 | 0.7 | 1.6889 / 31.1 | element 1 |
| 2 | infinity | 1.02 | 1.8061 / 40.9 | element 2 |
| 3 | -1.46 | 0.15 | air |  |
| 4 | 1.74 | 0.93 | 1.5831 / 59.4 | element 3 |
| 5 | -1.5 | 1.15 | 1.6889 / 31.1 | element 4 |
| 6 | infinity | 0.16 | air |  |
| 7 | infinity | 0.5 | 1.5163 / 64.1 | element 5 |
| 8 | infinity | 0.5 | 1.5163 / 64.1 | element 6 |
| 9 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface, object at the given distance |  | 0.03 | mm | 0.075 | printed | embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed as "924 mm"; 0.924 mm as in the other embodiments is meant.
- The patent only says that the aperture is near the image side of the first lens.
- The paraxial image lies 0.044 mm behind the last surface, the image plane at the printed 0.03 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
