# Reproduction lens, 8 elements, 100 mm, f/2

- lens: US4057328A/embodiment-4
- source: US4057328A
- example: Embodiment 4 in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 25.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.269 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.292 | 9.005 | 1.658 / 57.3 | element 1 |
| 2 | 133.279 | 1.334 | air |  |
| 3 | 28.255 | 8.271 | 1.678 / 53.4 | element 2 |
| 4 | 52.603 | 2.535 | 1.783 / 36.2 | element 3 |
| 5 | 18.831 | 6.337 | air |  |
| 6 | 46.768 | 3.202 | 1.511 / 60.5 | element 4 |
| 7 | 71.905 | 8.538 | air |  |
| 8 | -62.782 | 3.202 | 1.511 / 60.5 | element 5 |
| 9 | -54.248 | 6.337 | air |  |
| 10 | -19.576 | 2.535 | 1.74 / 31.7 | element 6 |
| 11 | -39.883 | 7.671 | 1.623 / 57.1 | element 7 |
| 12 | -23.1 | 0.667 | air |  |
| 13 | -163.534 | 5.069 | 1.694 / 53.3 | element 8 |
| 14 | -60.1 | 56.19758 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| f3 | focal length of the third lens component | surfaces 6 to 7 | 250.9 | mm | 0.5 | printed | Embodiment 4 in text.md |
| f4 | focal length of the fourth lens component | surfaces 8 to 9 | 692.8 | mm | 0.8 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it lies between the third and the fourth lens component. The middle of
  that space is taken, as in Embodiment 2.
- The lens is made for enlarging: the picture that is enlarged lies behind the last surface. The
  table gives no magnification, so the focus here is for an object at infinity, and the spherical
  aberration there is not that of the use.
- The table was read by an AI from the text of the patent and traced before it was taken.
