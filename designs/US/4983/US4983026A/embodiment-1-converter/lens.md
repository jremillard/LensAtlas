# Camera lens, 5 elements, 48.5 mm, f/5.6

- lens: US4983026A/embodiment-1-converter
- source: US4983026A
- example: Table 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 5.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 5 elements with spherical surfaces only. The focal length is 48.5 mm at f/5.6, with
a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.02 | 3.93 | 1.78831 / 47.32 | element 1 |
| 2 | 24.66 | 1.08 | air |  |
| 3 | -44.1 | 1.3 | 1.584 / 31 | element 2 |
| 4 | 9.35 | 1.93 | air |  |
| 5 | 18.26 | 2.15 | 1.4914 / 57.8 | element 3 |
| 6 | -18.26 | 1.1 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 5000 | 1.6 | 1.584 / 31 | element 4 |
| 9 | -24.13 | 1.5 | air |  |
| 10 | -18.96 | 1 | 1.72 / 52.14 | element 5 |
| 11 | 307.38 | 28.52 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 28.52 | mm | 0.2 | printed | Table 1 in text.md |
| ratio | power of the first converter lens divided by that of the whole converter |  | -1.67 |  | 0.006 | printed | values below Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The master lens group with the rear conversion lens group behind the stop, the long focal length
  of the camera. The master lens group alone is embodiment-1.
- The back focal length is that of 20 °C in Table 8. It counts from the last row of this table.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
