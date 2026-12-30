# Camera lens with an auxiliary lens for panorama pictures, 26.49 mm, f/4.7

- lens: US5315331A/embodiment-3
- source: US5315331A
- example: Table 6, embodiment 3 with master lens OL2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.49
- f_number: 4.7
- half_field_deg: 35.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical apparatus capable of performing a
panoramic photographing". It has 6 elements with spherical surfaces only. The focal length is 26.49
mm at f/4.7, with a half field of 35.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.408 | 0.9 | 1.58144 / 40.7 | element 1 |
| 2 | 7.214 | 2.6 | 1.72916 / 54.7 | element 2 |
| 3 | 13.406 | 1.2 | air |  |
| 4 | -21.962 | 0.9 | 1.68893 / 31.1 | element 3 |
| 5 | 9.368 | 0.3 | air |  |
| 6 | 13.614 | 2.7 | 1.80454 / 39.6 | element 4 |
| 7 | -18.452 | 2.8 | air |  |
| 8 | 141.778 | 2.5 | 1.78797 / 47.5 | element 5 |
| 9 | -24.392 | 1 | 1.60717 / 40.3 | element 6 |
| 10 | 60.209 | 16.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.49 | mm | 0.106 | printed | Table 6, embodiment 3 with master lens OL2 in text.md |
| bf | paraxial focus from the last surface |  | 16.6 | mm | 0.03 | printed | Table 6, embodiment 3 with master lens OL2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 7 are the master lens OL2. The other surfaces are the auxiliary lens, which is put
  behind it for panorama pictures.
- The text says that the light passes the photographing lens and then the diaphragm S. So the stop
  lies behind the master lens (surface 7); the distance is only drawn.
- The table was read by an AI from the text of the patent and traced before it was taken.
