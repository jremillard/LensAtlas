# Camera lens with an auxiliary lens for panorama pictures, 31.8 mm, f/4.6

- lens: US5315331A/embodiment-8
- source: US5315331A
- example: Table 11, embodiment 8 with master lens OL3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.8
- f_number: 4.6
- half_field_deg: 31.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical apparatus capable of performing a
panoramic photographing". It has 4 elements with spherical surfaces only. The focal length is 31.8
mm at f/4.6, with a half field of 31.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.08 | 3.3 | 1.6968 / 55.5 | element 1 |
| 2 | 14.734 | 1.17 | air |  |
| 3 | -20.732 | 1 | 1.6398 / 34.6 | element 2 |
| 4 | 11.755 | 0.47 | air |  |
| 5 | 19.201 | 2.6 | 1.8042 / 46.5 | element 3 |
| 6 | -19.201 | 8.8 | air |  |
| 7 | 69.14 | 4.7 | 1.713 / 54 | element 4 |
| 8 | 95.37 | 16.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.8 | mm | 0.127 | printed | Table 11, embodiment 8 with master lens OL3 in text.md |
| bf | paraxial focus from the last surface |  | 16.2 | mm | 0.03 | printed | Table 11, embodiment 8 with master lens OL3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the master lens OL3. The other surfaces are the auxiliary lens, which is put
  behind it for panorama pictures.
- The text says that the light passes the photographing lens and then the diaphragm S. So the stop
  lies behind the master lens (surface 6); the distance is only drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
