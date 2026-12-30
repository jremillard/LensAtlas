# Camera lens, 12 elements, 45.1 mm, f/2.8

- lens: US5936779A/embodiment-5
- source: US5936779A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.1
- f_number: 2.8
- half_field_deg: 15.335
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 12 elements with
spherical surfaces only. The focal length is 45.1 mm at f/2.8, with a half field of 15.335 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.335 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.9877 | 5.173 | 1.71615 / 53.84 | element 1 |
| 2 | -205.7361 | 0.15 | air |  |
| 3 | 20.3772 | 2.383 | 1.48915 / 70.2 | element 2 |
| 4 | 14.0173 | 6.356 | air |  |
| 5 | -33.6415 | 2 | 1.67158 / 33.04 | element 3 |
| 6 | 33.6153 | 2.043 | air |  |
| 7 | -157.4995 | 5.285 | 1.48915 / 70.2 | element 4 |
| 8 | 22.5607 | 3.5 | 1.85504 / 23.78 | element 5 |
| 9 | -1646.0575 | 2.128 | air |  |
| 10 | infinity | 3.293 | air | stop |
| 11 | -201.9275 | 7.545 | 1.48915 / 70.2 | element 6 |
| 12 | -15.4999 | 3.599 | 1.63004 / 35.7 | element 7 |
| 13 | -35.4231 | 12.161 | air |  |
| 14 | -40.3079 | 2.699 | 1.80642 / 34.97 | element 8 |
| 15 | 72.6733 | 6.959 | 1.48915 / 70.2 | element 9 |
| 16 | -29.2135 | 9.567 | air |  |
| 17 | 116.5068 | 9.854 | 1.48915 / 70.2 | element 10 |
| 18 | -29.9762 | 2 | 1.54212 / 59.57 | element 11 |
| 19 | -50.0229 | 1.35 | air |  |
| 20 | 74.0591 | 4 | 1.48915 / 70.2 | element 12 |
| 21 | -658.6796 | 1.8 | air |  |
| 22 | infinity | 2 | 1.51825 / 64.15 | glass block |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 18 | 1.51825 / 64.15 | glass block |
| 25 | infinity | 4 | air |  |
| 26 | infinity | 55 | 1.58566 / 46.33 | glass block |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 10 | 1.51825 / 64.15 | glass block |
| 29 | infinity | 1.130524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.1 | mm | 0.18 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last glass block is the prism or filter in front of the picture; everything is listed as plane
  plates.
- Space 18 is printed as "-2.000"; it is 2.000.
- The table was read by an AI from the text of the patent and traced before it was taken.
