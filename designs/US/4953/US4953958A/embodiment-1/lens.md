# Copying lens, 8 elements, 1 mm, f/8

- lens: US4953958A/embodiment-1
- source: US4953958A
- example: Embodiment 1 (numbered paragraph 30) in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Variable magnification duplicator
lens system". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/8, with
a half field of 27.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.17723 | 0.03477 | 1.63854 / 55.5 | element 1 |
| 2 | 0.26685 | 0.00436 | air |  |
| 3 | 0.16002 | 0.02045 | 1.68893 / 31.1 | element 2 |
| 4 | 0.12269 | 0.04681 | air |  |
| 5 | 1.15057 | 0.01477 | 1.51633 / 64.1 | element 3 |
| 6 | 22.72233 | 0.01136 | air |  |
| 7 | infinity | 0.01102 | 1.71736 / 29.5 | element 4 |
| 8 | 2.13903 | 0.02806 | air |  |
| 9 | infinity | 0.02806 | air | stop |
| 10 | -2.13903 | 0.01102 | 1.71736 / 29.5 | element 5 |
| 11 | infinity | 0.01136 | air |  |
| 12 | -22.72233 | 0.01477 | 1.51633 / 64.1 | element 6 |
| 13 | -1.15057 | 0.04681 | air |  |
| 14 | -0.12269 | 0.02045 | 1.68893 / 31.1 | element 7 |
| 15 | -0.16002 | 0.00436 | air |  |
| 16 | -0.26685 | 0.03477 | 1.63854 / 55.5 | element 8 |
| 17 | -0.17723 | 0.8037313 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 (numbered paragraph 30) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1 and is written for magnification -1; the lens is symmetric.
  The magnification range is -0.5 to -2 times. No object distance is printed, so the lens is checked
  with an object at infinity, as the printed focal length is.
- The text prints "-r_8 = 2.13903". The sign stands before the name and belongs to the drawing: with
  r8 = 2.13903, the mirror image of r9 = -2.13903, the focal length is 1.000.
- ts_1 and ts_2 (0.02806 each) are the distances from surfaces 8 and 9 to the stop. The changes of
  the spaces for other magnifications (paragraphs 35 to 50) are in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
