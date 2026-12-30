# Camera lens, 6 elements, 15 mm, f/2.88

- lens: US9918003B2/lens-table-14
- source: US9918003B2
- example: Lens table 14, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements with spherical surfaces only. The focal length is 15 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.268 | 1.3 | 1.62041 / 60.3 | element 1 |
| 2 | -51.647 | 3.16 | air |  |
| 3 | 5.7 | 1.4 | 1.5924 / 68.3 | element 2 |
| 4 | -12.8 | 0.6 | air |  |
| 5 | -9.999 | 0.8 | 1.80518 / 25.4 | element 3 |
| 6 | 191.283 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.214 | 1.2 | 1.64 / 60.1 | element 4 |
| 9 | 2.487 | 2.94 | air |  |
| 10 | 18.649 | 1.8 | 1.5924 / 68.3 | element 5 |
| 11 | 26.555 | 0.5 | air |  |
| 12 | 8.399 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 11.838 | 2.864331 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | lens table of Lens table 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.87 | mm | 0.0115 | printed | lens table of Lens table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
