# Anamorphic video lens, 7 elements, 8 mm, f/2.8

- lens: US5184223A/embodiment-1
- source: US5184223A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video camera by Olympus Optical Co., Ltd. from the patent "Electronic imaging
apparatus". The first two elements are flat in one direction and curved in the other, so that the
image is compressed in height by 1.33 times. The focal length is 8 mm in width and 6 mm in height at
f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The patent prints them as
  R and r. Both profiles are circles.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -96.6773, x: infinity | 0.8 | 1.72916 / 54.68 | element 1 |
| 2 | toroid | y: 9.0611, x: infinity | 3.0041 | air |  |
| 3 | toroid | y: 119.0446, x: infinity | 1.5 | 1.84666 / 23.78 | element 2 |
| 4 | toroid | y: -14.24, x: infinity | 1 | air |  |
| 5 | sphere | infinity | 1.5 | air | stop |
| 6 | sphere | 33.8324 | 2.149 | 1.84666 / 23.78 | element 3 |
| 7 | sphere | -67.3226 | 0.06 | air |  |
| 8 | sphere | -34.4206 | 1.2752 | 1.7552 / 27.51 | element 4 |
| 9 | sphere | 15.5428 | 2.2256 | air |  |
| 10 | sphere | 64.1271 | 2.2 | 1.6968 / 55.52 | element 5 |
| 11 | sphere | -10.465 | 0.15 | air |  |
| 12 | sphere | 10.9796 | 3.5 | 1.6968 / 55.52 | element 6 |
| 13 | sphere | -9.0363 | 0.8 | 1.84666 / 23.78 | element 7 |
| 14 | sphere | -29.6735 | 1 | air |  |
| 15 | sphere | infinity | 6 | 1.51633 / 64.15 |  |
| 16 | sphere | infinity | 1.099028 | air |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the XZ plane |  | 8 | mm | 0.032 | printed | Embodiment 1 in text.md |
| f_y | focal length in the YZ plane |  | 6 | mm | 0.03 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves out the fourth radius of the YZ plane. It is calculated here as -14.24, from two
  conditions that agree: the printed focal length of 6.0 mm needs -14.29, and one common focus of
  both planes, which the text asks for, needs -14.24.
- The image height is 2.9 in x (20 degrees) and 2.2 in y.
- The table was read by an AI from the text of the patent and traced before it was taken.
