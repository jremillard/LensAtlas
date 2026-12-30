# Camera lens with teleconverter, 7 elements, 141 mm, f/4

- lens: US4643536A/example-2-with-master-lens
- source: US4643536A
- example: Example 2 with master lens in text.md
- type: camera lens with teleconverter
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 141
- f_number: 4
- half_field_deg: 20.295
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Canon Kabushiki Kaisha from the patent "Rear conversion lens".
It has 7 elements with spherical surfaces only. The focal length is 141 mm at f/4, with a half field
of 20.295 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.295 degrees.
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
| 8 | infinity | 2.35 | air | stop |
| 9 | 100.45 | 1.93 | 1.804 / 46.6 | element 5 |
| 10 | 49.15 | 1.2 | air |  |
| 11 | 45.92 | 7.32 | 1.58144 / 40.7 | element 6 |
| 12 | -36.75 | 1.22 | air |  |
| 13 | -36.37 | 1.93 | 1.804 / 46.6 | element 7 |
| 14 | 180.95 | 83.83 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141 | mm | 0.564 | printed | Example 2 with master lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 83.83 | mm | 0.846 | printed | Example 2 with master lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 8 are the master lens of the patent with its diaphragm, surfaces 9 to 14 are
  conversion lens 2. The distance 2.35 between them is counted from the diaphragm: only then the
  printed focal length and back focus follow.
- The patent prints the focal length of the conversion lens alone, -184.7; the table gives -184.70.
- The table was read by an AI from the text of the patent and traced before it was taken.
