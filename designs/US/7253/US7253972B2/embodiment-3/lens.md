# Camera lens, 5 elements, 72.78 mm, f/2.8

- lens: US7253972B2/embodiment-3
- source: US7253972B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 72.78
- f_number: 2.8
- half_field_deg: not given
- magnification: -0.376
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Telephoto lens system". It has 5 elements with
spherical surfaces only. The focal length is 72.78 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 250.218 from surface 1.
- Stop: 8.64 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.95.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.667 | 11 | 1.51633 / 64.1 | element 1 |
| 2 | -928.005 | 3.91 | air |  |
| 3 | 22.936 | 7.46 | 1.43875 / 95 | element 2 |
| 4 | -28.851 | 0.9 | 1.834 / 37.2 | element 3 |
| 5 | 77.361 | 2.64 | air |  |
| 6 | -31.578 | 0.9 | 1.66998 / 39.3 | element 4 |
| 7 | 19.264 | 11.18 | air |  |
| 8 | 81.38 | 3.92 | 1.804 / 46.6 | element 5 |
| 9 | -38.255 | 1 | air |  |
| 10 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 11 | infinity | 57.002806 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.78 | mm | 0.291 | printed | lens table of Embodiment 3 in text.md |
| image | paraxial image behind the last surface of the table |  | 57.04 | mm | 0.228 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.376, like the distance of the
  image.
- The printed back focus belongs to the printed magnification, not to an object at infinity. It
  agrees with the image distance.
