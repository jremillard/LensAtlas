# Camera lens with teleconverter, 7 elements, 163 mm, f/4.6

- lens: US4643536A/example-3-with-master-lens
- source: US4643536A
- example: Example 3 with master lens in text.md
- type: camera lens with teleconverter
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 163
- f_number: 4.6
- half_field_deg: 17.77
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Canon Kabushiki Kaisha from the patent "Rear conversion lens".
It has 7 elements with spherical surfaces only. The focal length is 163 mm at f/4.6, with a half
field of 17.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.14 | 12.06 | 1.7725 / 49.6 | element 1 |
| 2 | 110.8 | 2.4 | air |  |
| 3 | -177.63 | 5.79 | 1.72151 / 29.2 | element 2 |
| 4 | 29.84 | 3.31 | air |  |
| 5 | 242.93 | 1.88 | 1.58144 / 40.7 | element 3 |
| 6 | 31.81 | 9.65 | 1.8061 / 40.9 | element 4 |
| 7 | -81.83 | 2.9 | air |  |
| 8 | infinity | 2.41 | air | stop |
| 9 | 75.87 | 1.21 | 1.883 / 40.8 | element 5 |
| 10 | 38.56 | 1.23 | air |  |
| 11 | 35.91 | 11.98 | 1.5927 / 35.3 | element 6 |
| 12 | -32.96 | 1.07 | air |  |
| 13 | -32.84 | 1.21 | 1.883 / 40.8 | element 7 |
| 14 | 164.72 | 91.91 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 163 | mm | 0.652 | printed | Example 3 with master lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 91.91 | mm | 0.978 | printed | Example 3 with master lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 8 are the master lens of the patent with its diaphragm, surfaces 9 to 14 are
  conversion lens 3. The distance 2.41 between them is counted from the diaphragm: only then the
  printed focal length and back focus follow.
- The conversion lens alone has a focal length of -133.97.
- The table was read by an AI from the text of the patent and traced before it was taken.
