# Camera lens with an auxiliary lens for panorama pictures, 25.5 mm, f/4

- lens: US5315331A/embodiment-1
- source: US5315331A
- example: Table 4, embodiment 1 with master lens OL1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.5
- f_number: 4
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical apparatus capable of performing a
panoramic photographing". It has 6 elements with spherical surfaces only. The focal length is 25.5
mm at f/4, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.553 | 1.6 | 1.51454 / 54.6 | element 1 |
| 2 | 12.897 | 12.1 | air |  |
| 3 | 13.541 | 8 | 1.78797 / 47.5 | element 2 |
| 4 | 49.286 | 1.3 | air |  |
| 5 | -26.032 | 1.4 | 1.69895 / 30.1 | element 3 |
| 6 | 12.046 | 0.4 | air |  |
| 7 | 19.311 | 2.7 | 1.79668 / 45.4 | element 4 |
| 8 | -19.311 | 6.25 | air |  |
| 9 | 103.765 | 4.7 | 1.79668 / 45.4 | element 5 |
| 10 | -20.088 | 1 | 1.60342 / 38.1 | element 6 |
| 11 | 48.844 | 15.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.5 | mm | 0.102 | printed | Table 4, embodiment 1 with master lens OL1 in text.md |
| bf | paraxial focus from the last surface |  | 15.1 | mm | 0.03 | printed | Table 4, embodiment 1 with master lens OL1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 8 are the master lens OL1. The other surfaces are the auxiliary lens, which is put
  behind it for panorama pictures.
- The text says that the light passes the photographing lens and then the diaphragm S. So the stop
  lies behind the master lens (surface 8); the distance is only drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
