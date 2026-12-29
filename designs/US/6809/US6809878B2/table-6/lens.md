# Zoom lens, 6 elements, 5.97 mm

- lens: US6809878B2/table-6
- source: US6809878B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.97
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 5.97 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.066 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | -34.975 | 0.7 | 1.7433 / 49.2 | element 2 |
| 3 | 8.191 | 13.838 | air |  |
| 4 | infinity | 0.6 | air | stop |
| 5 | 17.874 | 1.7 | 1.60602 / 57.4 | element 3, asphere |
| 6 | -13.857 | 0.2 | air | asphere |
| 7 | 5.843 | 2.65 | 1.834 / 37.3 | element 4 |
| 8 | -5.843 | 1 | 1.76182 / 26.6 | element 5 |
| 9 | 3.453 | 4.313 | air |  |
| 10 | 25.251 | 2.25 | 1.60602 / 57.4 | element 6, asphere |
| 11 | -9.601 | 1.275 | air | asphere |
| 12 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.998474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.99999163168 | -4.7182E-07 | 9.42658E-08 | -4.7182E-07 | -1.08181E-07 |
| 6 | -0.99999649512 | 1.69233E-07 | 1.011E-07 | -3.22999E-07 | -1.08181E-07 |
| 10 | -0.9999891809 | -3.22999E-07 | -1.08181E-07 | -3.22999E-07 | -1.08181E-07 |
| 11 | -0.999987844 | -8.0012E-07 | -6.06779E-08 | -8.0012E-07 | -6.06779E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.97 | mm | 0.0239 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.396 | mm | 0.0136 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
