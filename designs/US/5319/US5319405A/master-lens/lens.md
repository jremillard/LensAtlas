# Camera lens, 4 elements, 36 mm, f/3.6

- lens: US5319405A/master-lens
- source: US5319405A
- example: master lens, f 36, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 4 elements with
spherical surfaces only. The focal length is 36 mm at f/3.6, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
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
| 8 | infinity | 26.569981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Master lens, f 36 in text.md |
| bf | paraxial focus from the last surface of the table |  | 26.5 | mm | 0.106 | printed | lens table of master lens, f 36 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The first 8 surfaces of the numerical example with the conversion lens. The printed back focus of
  26.5 mm counts from the stop, surface 8.
