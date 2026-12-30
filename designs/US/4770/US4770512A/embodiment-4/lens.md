# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-4
- source: US4770512A
- example: Embodiment 4, in text.md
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
| 1 | 156.0642 | 11.2814 | 1.618 / 63.38 | element 1 |
| 2 | 89.4227 | 52.0924 | air |  |
| 3 | -466.0466 | 13.8049 | 1.48749 / 70.15 | element 2 |
| 4 | -240.7466 | 6.9012 | air |  |
| 5 | 228.576 | 17.9905 | 1.80518 / 25.43 | element 3 |
| 6 | infinity | 8.5576 | 1.66998 / 39.32 | element 4 |
| 7 | 96.7506 | 47.5796 | air |  |
| 8 | 94.3638 | 25.1225 | 1.816 / 46.62 | element 5 |
| 9 | -255.3891 | 0.7329 | air |  |
| 10 | -12303.5912 | 5.0454 | 1.5927 / 35.29 | element 6 |
| 11 | 105.6125 | 14.8167 | air |  |
| 12 | infinity | 13.9409 | air | stop |
| 13 | -72.4298 | 8.773 | 1.504 / 52 | element 7 |
| 14 | -119.3873 | 10.0162 | air | asphere |
| 15 | -98.7983 | 5.8771 | 1.84666 / 23.88 | element 8 |
| 16 | 356.366 | 25.243 | 1.7725 / 49.66 | element 9 |
| 17 | -94.6352 | 0.3451 | air |  |
| 18 | 23665.8076 | 16.563 | 1.7725 / 49.66 | element 10 |
| 19 | -116.6842 | 130.767608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 9.7754E-07 | 1.2012E-10 | -3.4164E-15 | -5.2452E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -627.417 | mm | 5.02 | printed | lens table of Embodiment 4 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -362.283 | mm | 2.9 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
