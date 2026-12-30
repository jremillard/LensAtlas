# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-2
- source: US4770512A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio wide-angle
photographic lens system". It has 10 elements and one aspheric surface. The focal length is 100 mm
at f/1.4, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.364 | 10.6196 | 1.58875 / 51.18 | element 1 |
| 2 | 88.6519 | 52.5418 | air |  |
| 3 | 513.1778 | 18.8774 | 1.58875 / 51.18 | element 2 |
| 4 | -486.5498 | 0.3622 | air |  |
| 5 | 271.7749 | 18.3096 | 1.80518 / 25.43 | element 3 |
| 6 | -2061.1302 | 11.1279 | 1.59551 / 39.21 | element 4 |
| 7 | 82.7968 | 34.4311 | air |  |
| 8 | 99.3778 | 28.5352 | 1.72 / 46.03 | element 5 |
| 9 | -173.1764 | 0.5916 | air |  |
| 10 | -2067.0856 | 4.9348 | 1.59551 / 39.21 | element 6 |
| 11 | 141.7259 | 11.8978 | air |  |
| 12 | infinity | 15.3023 | air | stop |
| 13 | -145.5991 | 8.0338 | 1.504 | element 7, asphere |
| 14 | infinity | 14.187 | air |  |
| 15 | -89.9779 | 5.2039 | 1.84666 / 23.88 | element 8 |
| 16 | 270.7431 | 27.2056 | 1.816 / 46.62 | element 9 |
| 17 | -81.6984 | 0.3544 | air |  |
| 18 | 2024.6124 | 15.5461 | 1.816 / 46.62 | element 10 |
| 19 | -152.0902 | 130.725121 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.0442E-06 | -1.6473E-10 | 4.7666E-15 | -5.1029E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -1084.463 | mm | 8.68 | printed | lens table of Embodiment 2 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -267.952 | mm | 2.14 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
