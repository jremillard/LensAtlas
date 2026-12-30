# Telephoto lens, 4 elements, 599.84 mm, f/6

- lens: US6816322B2/embodiment-6
- source: US6816322B2
- example: Table 7 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 599.84
- f_number: 6
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by PENTAX Corporation from the patent "Cemented lens group". It has 4 elements with
spherical surfaces only. The focal length is 599.84 mm at f/6, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 324.396 | 12 | 1.4388 / 95 | element 1 |
| 2 | -227.303 | 0 | 1.356 / 34.4 | adhesive layer |
| 3 | -231.242 | 8 | 1.5174 / 52.4 | element 2 |
| 4 | -1290.3 | 419.3 | air |  |
| 5 | 85.415 | 6 | 1.497 / 81.6 | element 3 |
| 6 | -178.281 | 12.5 | air |  |
| 7 | -120.133 | 4 | 1.4875 / 70.2 | element 4 |
| 8 | 83.902 | 183.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 599.84 | mm | 2.4 | printed | Table 7 in text.md |
| bf | paraxial focus from the last surface |  | 183.6 | mm | 3.59904 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is about the layer of silicone adhesive between the glasses. It takes up the stress
  when the glasses expand differently.
- The two faces have slightly different radii and touch at the center, so the adhesive layer has no
  thickness on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
