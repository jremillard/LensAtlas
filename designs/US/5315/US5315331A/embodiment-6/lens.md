# Camera lens with an auxiliary lens for panorama pictures, 30.48 mm, f/4.5

- lens: US5315331A/embodiment-6
- source: US5315331A
- example: Table 9, embodiment 6 with master lens OL3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.48
- f_number: 4.5
- half_field_deg: 32.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical apparatus capable of performing a
panoramic photographing". It has 5 elements with spherical surfaces only. The focal length is 30.48
mm at f/4.5, with a half field of 32.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.08 | 3.3 | 1.6968 / 55.5 | element 1 |
| 2 | 14.734 | 1.17 | air |  |
| 3 | -20.732 | 1 | 1.6398 / 34.6 | element 2 |
| 4 | 11.755 | 0.47 | air |  |
| 5 | 19.201 | 2.6 | 1.8042 / 46.5 | element 3 |
| 6 | -19.201 | 5.2 | air |  |
| 7 | 159.715 | 5.5 | 1.84042 / 43.3 | element 4 |
| 8 | -12.742 | 1 | 1.72342 / 38 | element 5 |
| 9 | 76.742 | 18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.48 | mm | 0.122 | printed | Table 9, embodiment 6 with master lens OL3 in text.md |
| bf | paraxial focus from the last surface |  | 18 | mm | 0.03 | printed | Table 9, embodiment 6 with master lens OL3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the master lens OL3. The other surfaces are the auxiliary lens, which is put
  behind it for panorama pictures.
- The text says that the light passes the photographing lens and then the diaphragm S. So the stop
  lies behind the master lens (surface 6); the distance is only drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
