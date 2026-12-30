# Camera lens, 7 elements, 7.35 mm, f/2.5

- lens: US5905597A/embodiment-4
- source: US5905597A
- example: Numerical Embodiment 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, toroid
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
toroidal surfaces. The focal length is 7.35 mm at f/2.5, with a half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Radii with two values: y: is in the y-z plane, x: in the x-z plane. Each toroid is the curve of
  the y-z plane turned about an axis parallel to y.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 239.18 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | sphere | -46.32 | 0.15 | air |  |
| 3 | sphere | 78.65 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | sphere | 7.05 | 12.53 | air |  |
| 5 | sphere | -92.78 | 5 | 1.5174 / 52.4 | element 3 |
| 6 | sphere | -12.98 | 2 | air |  |
| 7 | sphere | infinity | 7 | 1.5163 / 64.1 | glass block |
| 8 | sphere | infinity | 2 | air |  |
| 9 | sphere | infinity | 3.68 | air | stop |
| 10 | toroid | y: 10.11, x: 10.37 | 2.95 | 1.6968 / 55.5 | element 4 |
| 11 | sphere | -85.16 | 0.15 | air |  |
| 12 | sphere | 13.34 | 2 | 1.6968 / 55.5 | element 5 |
| 13 | sphere | 122.2 | 0.82 | air |  |
| 14 | sphere | -19.63 | 2.45 | 1.80518 / 25.4 | element 6 |
| 15 | sphere | 5.76 | 0.99 | air |  |
| 16 | sphere | 12.52 | 4.64 | 1.6031 / 60.7 | element 7 |
| 17 | toroid | y: -14.12, x: -10.93 | 0.68 | air |  |
| 18 | sphere | infinity | 5 | 1.5163 / 64.1 | glass block |
| 19 | sphere | infinity | 2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length | in the y-z plane | 7.35 | mm | 0.0294 | printed | Numerical Embodiment 4 in text.md |
| f_x | focal length | in the x-z plane | 7 | mm | 0.042 | printed | Numerical Embodiment 4 in text.md |
| bf_y | paraxial focus from the last surface | in the y-z plane | 2 | mm | 0.05 | printed | Numerical Embodiment 4 in text.md |
| bf_x | paraxial focus from the last surface | in the x-z plane | 2 | mm | 0.06 | printed | Numerical Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Digital camera lens that squeezes the picture a little: the focal length along x is 1.05 times
  shorter than along y, so that oblong pixels give a square picture. Two surfaces with two radii
  each do that.
- The second radius of the surface before the filter is printed as r18dx. The text names the
  seventeenth surface, and it is used for that one.
- The table was read by an AI from the text of the patent and traced before it was taken.
