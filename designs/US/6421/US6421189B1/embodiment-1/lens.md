# Telephoto lens, 6 elements, 195.99 mm, f/4.1

- lens: US6421189B1/embodiment-1
- source: US6421189B1
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.99
- f_number: 4.1
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 195.99 mm at f/4.1, with a half
field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.863 | 10.868 | 1.618 / 63.4 | element 1 |
| 2 | -1336.509 | 0.2 | air |  |
| 3 | 44.905 | 6.879 | 1.618 / 63.4 | element 2 |
| 4 | 121.091 | 1.991 | air |  |
| 5 | 746.782 | 2.994 | 1.63017 / 36.2 | element 3 |
| 6 | 32.625 | 15.327 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | 383.088 | 2 | 1.713 / 53.9 | element 4 |
| 9 | 22.897 | 5.358 | 1.71687 / 46.6 | element 5 |
| 10 | 77.745 | 38.408 | air |  |
| 11 | 156.708 | 3.69 | 1.63643 / 59 | element 6 |
| 12 | -355.651 | 100.28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.99 | mm | 0.784 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 100.28 | mm | 1.17594 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 is the diaphragm, which the patent does not number. Surface k of the patent is surface k
  + 1 from there on.
- The table was read by an AI from the text of the patent and traced before it was taken.
