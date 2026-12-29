# Telephoto lens, 6 elements, 25.78 mm, f/1.44

- lens: US6449104B2/embodiment-1
- source: US6449104B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.78
- f_number: 1.44
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., LTD from the patent "Gaussian lens". It has 6 elements
with spherical surfaces only. The focal length is 25.78 mm at f/1.44, with a half field of 1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.56 | 4.18 | 1.78826 / 49.2 | element 1 |
| 2 | -175.06 | 0.09 | air |  |
| 3 | 20.95 | 4.01 | 1.84013 / 44 | element 2 |
| 4 | 29.72 | 1.55 | air |  |
| 5 | -41.62 | 0.99 | 1.70025 / 29.9 | element 3 |
| 6 | 12.39 | 4.33 | air |  |
| 7 | infinity | 3.03 | air | stop |
| 8 | -21.79 | 0.99 | 1.78194 / 25.9 | element 4 |
| 9 | 31.57 | 4.67 | 1.84114 / 43.9 | element 5 |
| 10 | -16.65 | 0.08 | air |  |
| 11 | 23.11 | 2.7 | 1.84108 / 43.9 | element 6 |
| 12 | 163.85 | 0 | air |  |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | 11.244524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.78 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.25 | mm | 0.045 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
