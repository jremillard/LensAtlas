# Fisheye lens with relay, 12 elements, 1.35 mm, f/2.27

- lens: US7136236B2/example-1
- source: US7136236B2
- example: Example 1 in text.md
- type: fisheye relay lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -1.35
- f_number: 2.2742
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Olympus from the patent "Superwide-angle lens optical system". A small fisheye
objective forms an image at the field stop (surface 13), and a relay of two groups forms it again on
the sensor. Two mirrors (surfaces 18 and 27) fold the light between and behind the relay groups, to
make the camera flat; two such lenses side by side give stereo pictures. The focal length is -1.35
mm, negative because the final image is upright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.805 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 2.908 | 2.5 | air |  |
| 3 | 9.004 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 1.89 | 1 | air |  |
| 5 | 4.002 | 1.2 | 1.72825 / 28.46 | element 3 |
| 6 | 6.991 | 1.5 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -4.021 | 0.9 | 1.7725 / 49.6 | element 4 |
| 9 | -2.28 | 0.2 | air |  |
| 10 | 3.771 | 1.4 | 1.72916 / 54.68 | element 5 |
| 11 | -2.132 | 1.4 | 1.69895 / 30.13 | element 6 |
| 12 | 29.857 | 2.25 | air |  |
| 13 | infinity | 2.25 | air |  |
| 14 | -8.175 | 1.55 | 1.69895 / 30.13 | element 7 |
| 15 | -4.16 | 3.5 | air |  |
| 16 | 13.083 | 1.7 | 1.58913 / 61.14 | element 8 |
| 17 | -34.244 | 5.5 | air |  |
| 18 | infinity | 5 | air |  |
| 19 | -171.745 | 1.4 | 1.78472 / 25.68 | element 9 |
| 20 | 4.966 | 1.6 | 1.72916 / 54.68 | element 10 |
| 21 | 8.754 | 1 | air |  |
| 22 | 49.792 | 1.4 | 1.72916 / 54.68 | element 11 |
| 23 | -10.237 | 0.02 | air |  |
| 24 | 7.151 | 1.7 | 1.58913 / 61.14 | element 12 |
| 25 | -78.839 | 3.2 | air |  |
| 26 | infinity | 3.5 | 1.51633 / 64.14 | plate |
| 27 | infinity | 3.5 | 1.51633 / 64.14 | plate |
| 28 | infinity | 2.5 | air |  |
| 29 | infinity | 3 | 1.51633 / 64.14 | plate |
| 30 | infinity | 1.1578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1.35 | mm | 0.0054 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.1578 | mm | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 18 and 27 are mirrors. The table lists all distances as positive numbers, so the light
  path is unfolded here and the mirrors are plane surfaces without effect.
- The printed focal lengths of the objective (1.09) and of the two relay groups (7.17 and 9.42)
  follow from the table too.
- The table was read by an AI from the text of the patent and traced before it was taken.
