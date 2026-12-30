# Compact wide-angle lens for large cameras, 8 elements, 100 mm, f/5.6

- lens: US4773745A/embodiment-1
- source: US4773745A
- example: First set of data in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Jos. Schneider Optische Werke Kreuznach GmbH &amp; Co. KG from the patent "Compact
wide-angle objective". It has 8 elements with spherical surfaces only. The focal length is 100 mm at
f/5.6, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.152 | 2.517 | 1.4645 / 65.77 | element 1 |
| 2 | 20.221 | 3.51 | air |  |
| 3 | 29.616 | 6.623 | 1.755 / 52.3 | element 2 |
| 4 | 87.298 | 4.967 | 1.6254 / 35.56 | element 3 |
| 5 | 29.998 | 7 | air |  |
| 6 | 48.217 | 1.987 | 1.7725 / 49.6 | element 4 |
| 7 | 55.911 | 3.312 | air |  |
| 8 | 321.496 | 19.312 | 1.6204 / 60.33 | element 5 |
| 9 | -19.009 | 1.987 | 1.6668 / 33.01 | element 6 |
| 10 | -27.981 | 0.338 | air |  |
| 11 | -117.436 | 5.841 | 1.6204 / 60.33 | element 7 |
| 12 | -44.848 | 2.583 | air |  |
| 13 | -28.475 | 2.517 | 1.4787 / 58.7 | element 8 |
| 14 | 131.465 | 81.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | First set of data in text.md |
| bf | paraxial focus from the last surface |  | 81.9 | mm | 0.6 | printed | First set of data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives an image angle of 70 degrees at f/5.6 and of 80 degrees at f/11.
- The table was read by an AI from the text of the patent and traced before it was taken.
