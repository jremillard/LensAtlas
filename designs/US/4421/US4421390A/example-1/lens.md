# Wide-angle lens, 9 elements, 100 mm, f/1.4

- lens: US4421390A/example-1
- source: US4421390A
- example: EXAMPLE 1 in text.md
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
| 1 | 470.236 | 15.97 | 1.6223 / 53.2 | element 1 |
| 2 | 155.922 | 104.44 | air |  |
| 3 | -649.982 | 49.95 | 1.80518 / 25.4 | element 2 |
| 4 | -297.714 | 49.15 | air |  |
| 5 | 535.971 | 36.86 | 1.618 / 63.4 | element 3 |
| 6 | 113.778 | 131.96 | air |  |
| 7 | 217.689 | 86.01 | 1.70154 / 41.2 | element 4 |
| 8 | -190.178 | 14.01 | 1.71736 / 29.5 | element 5 |
| 9 | -565.632 | 15.36 | air |  |
| 10 | 841.143 | 44.6 | 1.6583 / 53.4 | element 6 |
| 11 | -260.312 | 16.46 | air |  |
| 12 | -172.018 | 13.52 | 1.80518 / 25.4 | element 7 |
| 13 | 218.193 | 20.89 | air |  |
| 14 | 801.641 | 38.09 | 1.6779 / 55.3 | element 8 |
| 15 | -200.659 | 1.23 | air |  |
| 16 | 276.716 | 37.6 | 1.744 / 44.7 | element 9 |
| 17 | -880.978 | 179.002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | EXAMPLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 179.002 | mm | 0.6 | printed | EXAMPLE 1 in text.md |
| fg1 | focal length of the first three elements, surfaces 1 to 6 |  | -158.9 |  | 0.1 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the fourth element is printed as 1.70514 (Abbe number 41.2) in all three examples.
  Used here: 1.70154, the glass with that Abbe number; two digits were changed round. In example 2
  it brings the focal length to 99.998 and the back focus to 179.383 (printed 100 and 179.381).
- The table lists the face plate of the camera tube behind the lens (surfaces 18 and 19). The
  printed back focus is that without the plate, so the plate is left out here: thickness 20.89,
  index 1.49782, Abbe number 66.8, 61.4 behind the lens.
- The focal length is 99.65 and the back focus 178.60, 0.4 % less than printed. Several small
  changes would explain it, so none is made.
- The table was read by an AI from the text of the patent and traced before it was taken.
