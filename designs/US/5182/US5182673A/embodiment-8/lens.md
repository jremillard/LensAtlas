# Zoom lens, 8 elements, 36.45 to 101.996 mm, f/2.86 to 5.89

- lens: US5182673A/embodiment-8
- source: US5182673A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.45 to 101.996
- f_number: 2.86 to 5.89
- half_field_deg: 31.7 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.45 to 101.996 mm at f/2.86 to
5.89, with a half field of 31.7 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.45 | 2.86 | 31.7 | 27.625 | 7.119203 |
| 2 | 60.999 | not given | not given | 10.847 | 17.08239 |
| 3 | 101.996 | 5.89 | 11.8 | 0.8 | 33.75414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.27 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 35.36 | 1.583 | air |  |
| 3 | 38.701 | 3.52 | 1.84666 / 23.82 | element 2 |
| 4 | 238.279 | d4 | air |  |
| 5 | 19.134 | 8.212 | 1.50378 / 66.89 | element 3 |
| 6 | -144.78 | 1.709 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 27.612 | 5.993 | 1.54072 / 47.2 | element 4, asphere |
| 9 | -30.027 | 0.1 | air |  |
| 10 | -29.479 | 0.8 | 1.84666 / 23.83 | element 5 |
| 11 | 70.64 | 3.433 | air |  |
| 12 | infinity | 12.701 | air |  |
| 13 | 61.406 | 7.707 | 1.69895 / 30.05 | element 6 |
| 14 | -14.007 | 0.8 | 1.883 / 40.8 | element 7 |
| 15 | -206.074 | 6.418 | air |  |
| 16 | -12.759 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 17 | -41.783 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.40389 | -9.27802E-06 | -8.57771E-08 | 9.34554E-11 | -2.70797E-12 |
| 16 | -0.73612 | -1.81533E-05 | 1.58156E-08 | -5.26505E-10 | 2.48946E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.45 | mm | 0.146 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 60.999 | mm | 0.244 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 101.996 | mm | 0.408 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 45 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- Surface 12 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
