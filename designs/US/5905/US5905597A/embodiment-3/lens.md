# Camera lens, 7 elements, 7.35 mm, f/2.5

- lens: US5905597A/embodiment-3
- source: US5905597A
- example: Numerical Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, biconic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- f_number: 2.5
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical apparatus". It has 7 elements and two
biconic surfaces. The focal length is 7.35 mm at f/2.5, with a half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Radii with two values: y: is in the y-z plane, x: in the x-z plane. Each such surface is a biconic
  with K = 0 in both directions.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 38.53 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | sphere | -76.23 | 0.15 | air |  |
| 3 | sphere | 23.68 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | sphere | 5.32 | 11.94 | air |  |
| 5 | sphere | -22.26 | 5 | 1.5174 / 52.4 | element 3 |
| 6 | sphere | -9.39 | 2 | air |  |
| 7 | sphere | infinity | 7 | 1.5163 / 64.1 | glass block |
| 8 | sphere | infinity | 1.5 | air |  |
| 9 | sphere | infinity | 3.62 | air | stop |
| 10 | sphere | 10.53 | 3.6 | 1.6968 / 55.5 | element 4 |
| 11 | sphere | -192.89 | 2.8 | air |  |
| 12 | biconic | y: -14.82, x: -13.17 | 2.94 | 1.80518 / 25.4 | element 5 |
| 13 | sphere | 8.69 | 0.46 | air |  |
| 14 | sphere | 11.59 | 2.5 | 1.6968 / 55.5 | element 6 |
| 15 | sphere | -39.93 | 0.15 | air |  |
| 16 | sphere | 22.82 | 3.94 | 1.7725 / 49.6 | element 7 |
| 17 | biconic | y: -26.29, x: -18.75 | 0.62 | air |  |
| 18 | sphere | infinity | 5 | 1.5163 / 64.1 | glass block |
| 19 | sphere | infinity | 4.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length | in the y-z plane | 7.35 | mm | 0.0294 | printed | Numerical Embodiment 3 in text.md |
| f_x | focal length | in the x-z plane | 7 | mm | 0.042 | printed | Numerical Embodiment 3 in text.md |
| bf_y | paraxial focus from the last surface | in the y-z plane | 4.05 | mm | 0.05 | printed | Numerical Embodiment 3 in text.md |
| bf_x | paraxial focus from the last surface | in the x-z plane | 4.05 | mm | 0.06 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Digital camera lens that squeezes the picture a little: the focal length along x is 1.05 times
  shorter than along y, so that oblong pixels give a square picture. Two surfaces with two radii
  each do that.
- The radius of surface 12 along y is printed as 14.82. Used here: -14.82, with the same sign as the
  radius along x (-13.17). With the plus sign the focal length along y would be 4.1 mm instead of
  7.35 mm.
- The text calls these surfaces anamorphic. Its formula is a picture and is not in the text; without
  aspheric terms it is taken as a biconic without conic constants.
- The table was read by an AI from the text of the patent and traced before it was taken.
