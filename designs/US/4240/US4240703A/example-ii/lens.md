# Telephoto lens with inner focusing, II, f/4

- lens: US4240703A/example-ii
- source: US4240703A
- example: EXAMPLE II in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.86654 to 1
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens". It has 8 elements with
spherical surfaces only. The focal length is 0.86654 to 1 mm at f/4, with a half field of 6.15
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d10 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 1 | inf | 0.1517 | 0.0913 | 0.3465845 |
| 2 | 0.86654 | 10.15 | 0.2254 | 0.0176 | 0.335448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3708 | 0.0497 | 1.48749 / 70.1 | element 1 |
| 2 | -0.5589 | 0.028 | air |  |
| 3 | -0.4576 | 0.0126 | 1.72342 / 38 | element 2 |
| 4 | 1.5258 | 0.0024 | air |  |
| 5 | 0.2533 | 0.0339 | 1.48749 / 70.1 | element 3 |
| 6 | 3.9656 | 0.0524 | air |  |
| 7 | 0.1501 | 0.0152 | 1.58913 / 61.1 | element 4 |
| 8 | 0.1992 | 0.0025 | air |  |
| 9 | 0.1975 | 0.005 | 1.58913 / 61.1 | element 5 |
| 10 | 0.1183 | d10 | air |  |
| 11 | 0.463 | 0.0106 | 1.7552 / 27.5 | element 6 |
| 12 | 1.3026 | 0.0025 | air |  |
| 13 | 1.4362 | 0.0071 | 1.66755 / 41.9 | element 7 |
| 14 | 0.1964 | d14 | air |  |
| 15 | 0.2269 | 0.0126 | 1.7552 / 27.5 | element 8 |
| 16 | 0.2853 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | EXAMPLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1.
- The table also prints 0.8626 as the focal length at the near setting. Calculated is 0.8665.
- The text places the diaphragm between surfaces 10 and 11, close to surface 10, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
