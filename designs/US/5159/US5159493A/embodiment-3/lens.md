# Photographic lens, 16 elements, 8 mm, f/1.4

- lens: US5159493A/embodiment-3
- source: US5159493A
- example: Embodiment 3 in text.md
- type: photographic lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 1.4
- half_field_deg: 34.5
- wavelength_um: 0.5461
- reading: AI

## Description

A photographic lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type wide angle lens
comprising a fixed group and movable corrective and rear groups". It has 16 elements with spherical
surfaces only. The focal length is 8 mm at f/1.4, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: 6.6 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.464 | 3.5 | 1.7762 / 49.6 | element 1 |
| 2 | 37.173 | 13.5 | air |  |
| 3 | 653.666 | 9 | 1.48915 / 70.2 | element 2 |
| 4 | -83.737 | 0.2 | air |  |
| 5 | 262.929 | 2.4 | 1.82548 / 45.3 | element 3 |
| 6 | 28.146 | 1.04 | air |  |
| 7 | 28.216 | 13.5 | 1.60718 / 38 | element 4 |
| 8 | -104.871 | 0.3 | air |  |
| 9 | 41.68 | 2.1 | 1.88814 / 40.8 | element 5 |
| 10 | 21.541 | 6.5 | air |  |
| 11 | 43.716 | 7.5 | 1.81264 / 25.4 | element 6 |
| 12 | -38.832 | 2.1 | 1.88814 / 40.8 | element 7 |
| 13 | 27.365 | 43.17 | air |  |
| 14 | -66.789 | 2 | 1.72309 / 49.1 | element 8 |
| 15 | 28.47 | 7 | 1.7231 / 29.5 | element 9 |
| 16 | -88.466 | 13.2 | air |  |
| 17 | -85.462 | 2.5 | 1.81264 / 25.4 | element 10 |
| 18 | 74.53 | 8 | 1.5343 / 48.9 | element 11 |
| 19 | -53.143 | 3.7 | air |  |
| 20 | -129.855 | 4 | 1.48915 / 70.2 | element 12 |
| 21 | -98.779 | 0.2 | air |  |
| 22 | 75.538 | 6.5 | 1.49845 / 81.6 | element 13 |
| 23 | -83.118 | 0.2 | air |  |
| 24 | 71.723 | 2 | 1.85649 / 32.3 | element 14 |
| 25 | 41.188 | 2.3 | air |  |
| 26 | 53.646 | 6 | 1.49845 / 81.6 | element 15 |
| 27 | -124.513 | 0.2 | air |  |
| 28 | 35.588 | 7 | 1.49845 / 81.6 | element 16 |
| 29 | -2530.3 | 2 | air |  |
| 30 | infinity | 33 | 1.58566 / 46.4 | filter or cover plate |
| 31 | infinity | 13.2 | 1.51872 / 64 | filter or cover plate |
| 32 | infinity | 8.280349 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.032 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 39.78 | mm | 0.12 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 0.5 % above the printed one, which has only one decimal.
- Two misprints of the patent text are corrected here: the radius of surface 22 is 75.538, the
  patent text has -75.538; the thickness of surface 18 is 8.0, the patent text has 0.8. With the
  printed numbers the focal length is 17.9 mm and the back focus 102.6 mm. With both changes the
  printed focal length of 8.0 mm and the printed back focus of 39.78 mm follow, and embodiment 4,
  which has the same construction, has a positive radius and a thick lens at these places.
- The table was read by an AI from the text of the patent and traced before it was taken.
