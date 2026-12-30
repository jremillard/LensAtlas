# Copying lens, 4 elements, 10 mm, f/4.8

- lens: US5493449A/embodiment-2
- source: US5493449A
- example: Embodiment 2, table 2 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4.8
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Imagery lens system". It has 4
elements with spherical surfaces only. The focal length is 10 mm at f/4.8, with a half field of 16.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.1092 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9528 | 0.8129 | 1.7725 / 49.6 | element 1 |
| 2 | -30.6199 | 0.3689 | air |  |
| 3 | -7.8259 | 0.2621 | 1.61293 / 36.9 | element 2 |
| 4 | 5.1692 | 0.1941 | air |  |
| 5 | -8.6329 | 0.2402 | 1.64769 / 33.9 | element 3 |
| 6 | 4.4089 | 0.2184 | air |  |
| 7 | 7.6242 | 1.4415 | 1.7725 / 49.6 | element 4 |
| 8 | -4.8499 | 8.485195 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 2, table 2 in text.md |
| f1 | focal length of the first lens, surfaces 1 to 2 |  | 4.5788 | mm | 0.005 | printed | printed ratio f1/f behind the table |
| f4 | focal length of the fourth lens, surfaces 7 to 8 |  | 4.0407 | mm | 0.005 | printed | printed ratio f4/f behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens. The place in this space is
  not printed.
- The patent gives F/4.8 and half the field angle of 16.3 degrees for all embodiments, and the
  magnification -0.126 of use. Here the object is far away.
- Misprint corrected: radius 4 is printed as 5.6192 and taken as 5.1692, two digits exchanged. Then
  the focal length is 10.003 (printed 10) instead of 9.44.
- The table was read by an AI from the text of the patent and traced before it was taken.
