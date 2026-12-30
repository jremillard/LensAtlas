# Camera lens, 7 elements, 59.6 mm, f/5.96

- lens: US5319405A/master-and-conversion-lens
- source: US5319405A
- example: master lens with conversion lens, f 59.6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.6
- f_number: 5.96
- half_field_deg: 19.95
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 7 elements with
spherical surfaces only. The focal length is 59.6 mm at f/5.96, with a half field of 19.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.11 | 5.61 | 1.77250 / 49.6 | element 1 |
| 2 | 34.56 | 0.85 | air |  |
| 3 | -46.22 | 1.68 | 1.72151 / 29.2 | element 2 |
| 4 | 11.68 | 1.13 | air |  |
| 5 | 58.69 | 0.68 | 1.58144 / 40.7 | element 3 |
| 6 | 11.9 | 3.67 | 1.80610 / 40.9 | element 4 |
| 7 | -26.53 | 1.04 | air |  |
| 8 | infinity | 1.5 | air | stop |
| 9 | -71.67 | 1.64 | 1.68893 / 31.1 | element 5 |
| 10 | -13.02 | 0.95 | air |  |
| 11 | -11.68 | 0.7 | 1.88300 / 40.8 | element 6 |
| 12 | 35.73 | 0.09 | air |  |
| 13 | 22.85 | 2.12 | 1.53256 / 45.9 | element 7 |
| 14 | -41.41 | 36.150414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.6 | mm | 0.238 | printed | lens table of Master lens with conversion lens, f 59.6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.1 | mm | 0.144 | printed | lens table of master lens with conversion lens, f 59.6 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Surfaces 1 to 7 are the master lens. Surfaces 9 to 14 are the conversion lens, which swings in
  behind the stop.
