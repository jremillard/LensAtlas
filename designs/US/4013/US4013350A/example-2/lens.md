# Wide-angle lens, 10 elements, 100 mm, f/2

- lens: US4013350A/example-2
- source: US4013350A
- example: Table II in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 50.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large aperture
superwide-angle lens". It has 10 elements with spherical surfaces only. The focal length is 100 mm
at f/2, with a half field of 50.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 365.854 | 46.49 | 1.48749 / 70.1 | element 1 |
| 2 | 1140.959 | 1.08 | air |  |
| 3 | 174.465 | 9.73 | 1.834 / 37.2 | element 2 |
| 4 | 94.271 | 36.93 | air |  |
| 5 | 186.957 | 8.65 | 1.618 / 63.4 | element 3 |
| 6 | 91.877 | 36.07 | air |  |
| 7 | 236.259 | 8.65 | 1.618 / 63.4 | element 4 |
| 8 | 91.949 | 22.87 | air |  |
| 9 | infinity | 8.11 | 1.5168 / 64.2 | filter |
| 10 | infinity | 22.87 | air |  |
| 11 | 219.886 | 82.5 | 1.80518 / 25.4 | element 5 |
| 12 | -253.545 | 25.24 | air |  |
| 13 | 578.573 | 39.79 | 1.64 / 60.2 | element 6 |
| 14 | -108.865 | 6.49 | 1.84666 / 23.9 | element 7 |
| 15 | 252.722 | 10.96 | air |  |
| 16 | -479.719 | 18.71 | 1.48749 / 70.1 | element 8 |
| 17 | -123.94 | 0.54 | air |  |
| 18 | -4178.124 | 15.78 | 1.57135 / 52.9 | element 9 |
| 19 | -206.188 | 1.08 | air |  |
| 20 | 540.043 | 16.44 | 1.53172 / 48.9 | element 10 |
| 21 | -468.648 | 198.906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 198.906 | mm | 0.6 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The filter stands in the space behind surface 8 (the table says so and prints its thickness, not
  its glass or place). Read here as common BK7 glass, 1.5168 / 64.2, in the middle of the printed
  space, which is counted without the filter: then the printed focal lengths of lenses 1 to 7 and of
  the whole lens follow, without the filter they are 3 to 4 percent off.
- The patent prints no number for d9, neither in Table II nor in claim 2. It is calculated: with
  82.5 the printed focal length (100) and the printed back focus (198.906) both follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
