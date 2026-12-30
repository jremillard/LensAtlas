# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-1
- source: US4770512A
- example: Embodiment 1, in text.md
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
| 1 | 212.7228 | 10.7345 | 1.58921 / 41.08 | element 1 |
| 2 | 90.7741 | 52.701 | air |  |
| 3 | 984.8515 | 18.6507 | 1.58913 / 60.97 | element 2 |
| 4 | -484.2667 | 0.3661 | air |  |
| 5 | 196.7089 | 18.347 | 1.80518 / 25.43 | element 3 |
| 6 | -5584.2503 | 11.1192 | 1.58921 / 41.08 | element 4 |
| 7 | 72.3487 | 34.6362 | air |  |
| 8 | 105.89 | 28.8438 | 1.713 / 53.84 | element 5 |
| 9 | -161.2411 | 0.598 | air |  |
| 10 | -1131.6585 | 5.0159 | 1.58921 / 41.08 | element 6 |
| 11 | 153.2492 | 12.0409 | air |  |
| 12 | infinity | 15.4852 | air | stop |
| 13 | -151.8295 | 8.1081 | 1.51742 / 52.41 | element 7, asphere |
| 14 | infinity | 14.3342 | air |  |
| 15 | -101.5101 | 5.2589 | 1.84666 / 23.88 | element 8 |
| 16 | 250.1086 | 26.7816 | 1.816 / 46.62 | element 9 |
| 17 | -82.7431 | 0.3581 | air |  |
| 18 | 921.0977 | 14.2882 | 1.816 / 46.62 | element 10 |
| 19 | -184.3846 | 132.142929 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -7.9764E-07 | -9.3688E-11 | -7.8646E-16 | -3.2028E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -697.73 | mm | 5.58 | printed | lens table of Embodiment 1 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -277.804 | mm | 2.22 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
