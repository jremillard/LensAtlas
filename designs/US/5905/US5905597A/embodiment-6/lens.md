# Wide-angle lens, 9 elements, 4.116 mm, f/2.5

- lens: US5905597A/embodiment-6
- source: US5905597A
- example: Numerical Embodiment 6 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.116
- f_number: 2.5
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical apparatus". It has 9 elements
and two toroidal surfaces. The focal length is 4.116 mm at f/2.5, with a half field of 41
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Radii with two values: y: is in the y-z plane, x: in the x-z plane. Each toroid is the curve of
  the y-z plane turned about an axis parallel to y.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 14.1 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | sphere | 7.14 | 4.03 | air |  |
| 3 | sphere | 679.21 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | sphere | 12.04 | 3.4 | air |  |
| 5 | sphere | 13.62 | 4.2 | 1.5317 / 48.9 | element 3 |
| 6 | sphere | -15.02 | 3 | air |  |
| 7 | sphere | 17.14 | 0.69 | 1.5163 / 64.1 | element 4 |
| 8 | toroid | y: 5.44, x: 4.95 | 5.71 | air |  |
| 9 | sphere | -12.94 | 4.99 | 1.7725 / 49.6 | element 5 |
| 10 | toroid | y: -9.27, x: -8.97 | 1.99 | air |  |
| 11 | sphere | infinity | 2.99 | air | stop |
| 12 | sphere | 7.09 | 1.99 | 1.72 / 50.2 | element 6 |
| 13 | sphere | 14.96 | 0.49 | air |  |
| 14 | sphere | 13.74 | 1.99 | 1.72 / 50.2 | element 7 |
| 15 | sphere | -11.55 | 0.25 | air |  |
| 16 | sphere | -8.35 | 2.05 | 1.8052 / 25.4 | element 8 |
| 17 | sphere | 5.78 | 0.48 | air |  |
| 18 | sphere | 24.52 | 2.19 | 1.8348 / 42.7 | element 9 |
| 19 | sphere | -8.35 | 1.99 | air |  |
| 20 | sphere | infinity | 4.99 | 1.5163 / 64.1 | glass block |
| 21 | sphere | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length | in the y-z plane | 4.116 | mm | 0.0165 | printed | Numerical Embodiment 6 in text.md |
| f_x | focal length | in the x-z plane | 3.92 | mm | 0.0235 | printed | Numerical Embodiment 6 in text.md |
| bf_y | paraxial focus from the last surface | in the y-z plane | 2.02 | mm | 0.05 | printed | Numerical Embodiment 6 in text.md |
| bf_x | paraxial focus from the last surface | in the x-z plane | 2.02 | mm | 0.06 | printed | Numerical Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Digital camera lens that squeezes the picture a little: the focal length along x is 1.05 times
  shorter than along y, so that oblong pixels give a square picture. Two surfaces with two radii
  each do that.
- The table was read by an AI from the text of the patent and traced before it was taken.
