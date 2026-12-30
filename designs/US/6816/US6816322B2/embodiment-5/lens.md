# Telephoto lens, 3 elements, 899.66 mm, f/9

- lens: US6816322B2/embodiment-5
- source: US6816322B2
- example: Table 6 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 899.66
- f_number: 9
- half_field_deg: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by PENTAX Corporation from the patent "Cemented lens group". It has 3 elements with
spherical surfaces only. The focal length is 899.66 mm at f/9, with a half field of 1.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 362.797 | 10 | 1.5163 / 64.1 | element 1 |
| 2 | 184.898 | 0 | 1.356 / 34.4 | adhesive layer |
| 3 | 182.269 | 12.5 | 1.4388 / 95 | element 2 |
| 4 | -773.864 | 0 | 1.356 / 34.4 | adhesive layer |
| 5 | -826.356 | 10 | 1.5174 / 52.4 | element 3 |
| 6 | -2744.353 | 877.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 899.66 | mm | 3.6 | printed | Table 6 in text.md |
| bf | paraxial focus from the last surface |  | 877.79 | mm | 5.39796 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is about the layer of silicone adhesive between the glasses. It takes up the stress
  when the glasses expand differently.
- The two faces have slightly different radii and touch at the center, so the adhesive layer has no
  thickness on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
