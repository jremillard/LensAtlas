# Telephoto lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-6
- source: US6421189B1
- example: Embodiment 6 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field
of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.985 | 8.814 | 1.5924 / 68.3 | element 1 |
| 2 | -2222.678 | 1.988 | air |  |
| 3 | 47.253 | 8.294 | 1.618 / 63.4 | element 2 |
| 4 | 145.635 | 1.28 | air |  |
| 5 | 582.939 | 8 | 1.62588 / 35.7 | element 3 |
| 6 | 32.604 | 11.507 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 358.797 | 5 | 1.80518 / 25.4 | element 4 |
| 9 | -118.166 | 2 | 1.762 / 40.1 | element 5 |
| 10 | 83.475 | 41.514 | air |  |
| 11 | 108.373 | 4.2 | 1.48749 / 70.2 | element 6 |
| 12 | -353.289 | 94.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 94.9 | mm | 1.176 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 is the diaphragm, which the patent does not number. Surface k of the patent is surface k
  + 1 from there on.
- The table was read by an AI from the text of the patent and traced before it was taken.
