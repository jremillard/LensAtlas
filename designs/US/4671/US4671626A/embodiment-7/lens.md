# Camera lens, 5 elements, 100 mm, f/2

- lens: US4671626A/embodiment-7
- source: US4671626A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and 1 aspheric surface. The focal length is 100 mm at f/2, with a half field of 14.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.513 | 10.6 | 1.6968 / 56.47 | element 1 |
| 2 | 501.42 | 0.31 | air |  |
| 3 | 38.056 | 7.2 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 26.927 | 11.5 | air |  |
| 5 | -59.271 | 3.5 | 1.75 / 25.14 | element 3 |
| 6 | 78.505 | 12 | air |  |
| 7 | -89.844 | 5.7 | 1.7725 / 54.71 | element 4 |
| 8 | -45.44 | 0.31 | air |  |
| 9 | 72.904 | 7.8 | 1.7725 / 54.71 | element 5 |
| 10 | 673.918 | 64.84617 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.9075591E-07 | -1.9603087E-09 | 2.5842258E-12 | -2.3441377E-15 | -1.0221357E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the coefficient c of surface 3 is printed as -0.19603087 x 10^-3 and taken as
  -0.19603087 x 10^-8. As printed, no light gets through; with 10^-8 the light from the middle of
  the picture meets within 0.13 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
