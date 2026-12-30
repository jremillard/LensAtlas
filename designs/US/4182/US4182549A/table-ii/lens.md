# Wide angle lens, 6 elements, f/2.8

- lens: US4182549A/table-ii
- source: US4182549A
- example: TABLE II in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.954
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Compact wide angle lens". It has 6 elements
with spherical surfaces only. The focal length is 34.954 mm at f/2.8, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.566 | 2.5 | 1.607 / 56.7 | element 1 |
| 2 | 13.72 | 6.46 | air |  |
| 3 | 29.451 | 4.5 | 1.773 / 49.6 | element 2 |
| 4 | -427.934 | 5.09 | air |  |
| 5 | 39.406 | 6 | 1.618 / 55.2 | element 3 |
| 6 | -26.522 | 4.83 | air |  |
| 7 | -18.724 | 1.5 | 1.785 / 26.1 | element 4 |
| 8 | 48.112 | 1.4 | air |  |
| 9 | -31.327 | 2.39 | 1.773 / 49.6 | element 5 |
| 10 | -16.526 | 0.2 | air |  |
| 11 | -129.256 | 2.13 | 1.762 / 40.3 | element 6 |
| 12 | -33.339 | 38.96225 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | image height | half field 31.5 degrees | 21.6 | mm | 1.2 | printed | text, "field angles of up to 63°" on 35 mm film (half diagonal 21.6 mm) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed. It is 34.95 mm by calculation. That fits the printed field of 63
  degrees on 35 mm film. The aperture f/2.8 and the field are printed for the patent as a whole.
- The table was read by an AI from the text of the patent and traced before it was taken.
