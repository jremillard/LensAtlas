# Camera lens, 8 elements, 100 mm, f/2

- lens: US4019810A/example-4
- source: US4019810A
- example: Example 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic wide angle lens".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221.75 | 4.757 | 1.49831 / 65 | element 1 |
| 2 | 70.339 | 29.41 | air |  |
| 3 | -316.656 | 10.764 | 1.6779 / 53.3 | element 2 |
| 4 | -191.116 | 4.722 | air |  |
| 5 | 96.181 | 4.618 | 1.713 / 53.9 | element 3 |
| 6 | 53.646 | 24.27 | air |  |
| 7 | 92.708 | 11.389 | 1.72342 / 38 | element 4 |
| 8 | 63.7 | 50.451 | 1.8061 / 40.9 | element 5 |
| 9 | -139.976 | 13.681 | air |  |
| 10 | -102.431 | 5 | 1.84666 / 23.9 | element 6 |
| 11 | 134.307 | 7.917 | air |  |
| 12 | -272.177 | 11.319 | 1.734 / 51.5 | element 7 |
| 13 | -74.233 | 0.347 | air |  |
| 14 | -6944.444 | 12.778 | 1.726 / 53.6 | element 8 |
| 15 | -128.753 | 126.732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 126.732 | mm | 0.2 | printed | Example 4 in text.md |
| f_a | focal length of lenses L1 to L6 | surfaces 1 to 11 | -154.895 | mm | 0.5 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r4 has lost its minus sign in claim 4; the description has -191.116.
- The thickness of lens L6 is missing in the description. It is from claim 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
