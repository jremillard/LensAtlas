# Wide-angle lens, 9 elements, 100 mm, f/1.4

- lens: US4421390A/example-3
- source: US4421390A
- example: EXAMPLE 3 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kagaku Kogyo Kabushiki Kaisha from the patent "Bright wide-angle lens for
compact color video cameras". It has 9 elements with spherical surfaces only. The focal length is
100 mm at f/1.4, with a half field of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 473.541 | 15.96 | 1.6223 / 53.2 | element 1 |
| 2 | 155.895 | 108.13 | air |  |
| 3 | -639.702 | 51.44 | 1.80518 / 25.4 | element 2 |
| 4 | -301.437 | 52.1 | air |  |
| 5 | 543.943 | 35.46 | 1.618 / 63.4 | element 3 |
| 6 | 114.155 | 131.33 | air |  |
| 7 | 217.565 | 77.41 | 1.70154 / 41.2 | element 4 |
| 8 | -191.629 | 14 | 1.71736 / 29.5 | element 5 |
| 9 | -549.137 | 14.15 | air |  |
| 10 | 841.499 | 43.48 | 1.6583 / 53.4 | element 6 |
| 11 | -259.44 | 16.96 | air |  |
| 12 | -172.252 | 21.32 | 1.80518 / 25.4 | element 7 |
| 13 | 217.516 | 22.13 | air |  |
| 14 | 816.84 | 37.61 | 1.6779 / 55.3 | element 8 |
| 15 | -200.68 | 1.23 | air |  |
| 16 | 271.327 | 37.2 | 1.744 / 44.7 | element 9 |
| 17 | -1152.429 | 181.98 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 3 in text.md |
| bf | paraxial focus from the last surface |  | 181.98 | mm | 0.6 | printed | EXAMPLE 3 in text.md |
| fg1 | focal length of the first three elements, surfaces 1 to 6 |  | -155.188 |  | 0.1 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the fourth element is printed as 1.70514 (Abbe number 41.2) in all three examples.
  Used here: 1.70154, the glass with that Abbe number; two digits were changed round. In example 2
  it brings the focal length to 99.998 and the back focus to 179.383 (printed 100 and 179.381).
- The table lists the face plate of the camera tube behind the lens (surfaces 18 and 19). The
  printed back focus is that without the plate, so the plate is left out here: thickness 20.89,
  index 1.49782, Abbe number 66.8, 61.4 behind the lens.
- The space d_11 is printed as 10.96. Used here: 16.96. With it the focal length is 99.994 and the
  back focus 181.980 as printed, and the rays meet; with 10.96 they are 98.8 and 188.2. The other
  examples have 16.46 and 16.50.
- The table was read by an AI from the text of the patent and traced before it was taken.
