# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4394073A/embodiment-3
- source: US4394073A
- example: Third Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Compact wide angle lens". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.2855 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.565 | 8.57 | 1.781 / 44.5 | element 1 |
| 2 | 74.22 | 5.713 | air |  |
| 3 | -204.935 | 2.857 | 1.78472 / 25.7 | element 2 |
| 4 | 42.997 | 4.571 | air |  |
| 5 | 38.167 | 2.857 | 1.62374 / 47 | element 3 |
| 6 | 30.28 | 7.142 | 1.6223 / 53.1 | element 4 |
| 7 | -2093.039 | 7.999 | air |  |
| 8 | 105.514 | 8.57 | 1.79504 / 28.4 | element 5 |
| 9 | -458.112 | 10.284 | air |  |
| 10 | -22.159 | 2.857 | 1.78797 / 47.5 | element 6 |
| 11 | -39.381 | 40.223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Third Embodiment in text.md |
| bf | paraxial focus from the last surface |  | 40.223 | mm | 0.6 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the cemented surface r'_5. Here the surfaces are counted through.
- The table was read by an AI from the text of the patent and traced before it was taken.
