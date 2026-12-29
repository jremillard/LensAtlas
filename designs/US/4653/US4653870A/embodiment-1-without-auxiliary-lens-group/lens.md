# Camera lens, 4 elements, 122.688 mm, f/4.67

- lens: US4653870A/embodiment-1-without-auxiliary-lens-group
- source: US4653870A
- example: Embodiment 1, without the auxiliary lens group, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 122.688
- f_number: 4.67
- half_field_deg: 24.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact vari-focal photographic lens
system". It has 4 elements with spherical surfaces only. The focal length is 122.688 mm at f/4.67,
with a half field of 24.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.115 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.4069 | 9.1537 | 1.7725 / 49.66 | element 1 |
| 2 | 77.8635 | 4.8311 | air |  |
| 3 | -139.4859 | 2.5427 | 1.78472 / 25.71 | element 2 |
| 4 | 63.3084 | 7.292 | air |  |
| 5 | 71.2355 | 10.0027 | 1.8061 / 40.95 | element 3 |
| 6 | -123.5363 | 8.4222 | air |  |
| 7 | infinity | 19.8094 | air | stop |
| 8 | -22.656 | 2.5427 | 1.50137 / 56.4 | element 4 |
| 9 | -34.1279 | 58.856498 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 122.688 | mm | 0.491 | printed | lens table of Embodiment 1, without the auxiliary lens group in text.md |
| bf | paraxial focus from the last surface of the table |  | 58.857 | mm | 0.235 | printed | lens table of Embodiment 1, without the auxiliary lens group in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
