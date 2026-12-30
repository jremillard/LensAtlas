# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4110007A/embodiment-1
- source: US4110007A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.2, with a
half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 16.79 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.502 | 10.04 | 1.8061 / 40.9 | element 1 |
| 2 | 402.6 | 0.23 | air |  |
| 3 | 46.938 | 10.57 | 1.8061 / 40.9 | element 2 |
| 4 | 78.859 | 4.3 | air |  |
| 5 | 95.186 | 2.64 | 1.7847 / 26.2 | element 3 |
| 6 | 30.963 | 33.58 | air |  |
| 7 | -34.82 | 2.2 | 1.78472 / 25.7 | element 4 |
| 8 | 892.9 | 12.78 | 1.79952 / 42.2 | element 5 |
| 9 | -59.776 | 0.18 | air |  |
| 10 | -147.16 | 10.39 | 1.7859 / 44.1 | element 6 |
| 11 | -55.823 | 0.23 | air |  |
| 12 | 169.635 | 6.16 | 1.7859 / 44.1 | element 7 |
| 13 | -395.38 | 69.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 69.71 | mm | 0.6 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
