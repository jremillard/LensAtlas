# Camera lens, 8 elements, 100 mm, f/2

- lens: US4019810A/example-2
- source: US4019810A
- example: Example 2 in text.md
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
| 1 | 161.392 | 4.167 | 1.51633 / 64.1 | element 1 |
| 2 | 65.764 | 30.833 | air |  |
| 3 | -284.153 | 20.139 | 1.72 / 50.2 | element 2 |
| 4 | -223.321 | 5.486 | air |  |
| 5 | 83.656 | 4.167 | 1.713 / 53.9 | element 3 |
| 6 | 54.749 | 22.986 | air |  |
| 7 | 114.99 | 48.854 | 1.8061 / 40.9 | element 4 |
| 8 | -49.854 | 10.938 | 1.72342 / 38 | element 5 |
| 9 | -177.063 | 21.25 | air |  |
| 10 | -110.33 | 4.167 | 1.84666 / 23.9 | element 6 |
| 11 | 171.084 | 7.326 | air |  |
| 12 | -228.944 | 12.396 | 1.734 / 51.5 | element 7 |
| 13 | -78.323 | 0.521 | air |  |
| 14 | 3317.347 | 12.222 | 1.734 / 51.5 | element 8 |
| 15 | -126.916 | 127.467 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 127.467 | mm | 0.2 | printed | Example 2 in text.md |
| f_a | focal length of lenses L1 to L6 | surfaces 1 to 11 | -170.561 | mm | 0.5 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of lens L6 (surface 10) is missing in the description and in claim 2. Used: 4.167,
  the thickness of L1 and L3; in example 1 these three are equal too. It hardly matters: 1 mm more
  changes the focal length by less than 0.001 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
