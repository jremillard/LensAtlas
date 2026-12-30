# Telephoto lens, 4 elements, 600.06 mm, f/6

- lens: US6816322B2/embodiment-3
- source: US6816322B2
- example: Table 3 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 600.06
- f_number: 6
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by PENTAX Corporation from the patent "Cemented lens group". It has 4 elements with
spherical surfaces only. The focal length is 600.06 mm at f/6, with a half field of 2.1 degrees.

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
| 1 | 354.94 | 12.5 | 1.4388 / 95 | element 1 |
| 2 | -279.126 | 0.1 | 1.356 / 34.4 | adhesive layer |
| 3 | -279.126 | 8 | 1.5174 / 52.4 | element 2 |
| 4 | -1793.782 | 453.8 | air |  |
| 5 | 117.859 | 6 | 1.497 / 81.6 | element 3 |
| 6 | -113.351 | 4.3 | air |  |
| 7 | -101.393 | 4 | 1.4875 / 70.2 | element 4 |
| 8 | 145.248 | 228.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 600.06 | mm | 2.4 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 228.01 | mm | 3.60036 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is about the layer of silicone adhesive between the glasses. It takes up the stress
  when the glasses expand differently.
- The table was read by an AI from the text of the patent and traced before it was taken.
