# Camera lens, 7 elements, 22.9 mm

- lens: US9297983B2/example-5
- source: US9297983B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.9
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 7 elements and 2 aspheric surfaces. The focal length is 22.9 mm, with a half field
of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 5, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.91 | 1.2 | 1.6889 / 31.16 | element 1 |
| 2 | 21.954 | 0.1 | air | asphere |
| 3 | 13.854 | 3.3 | 1.883 / 40.8 | element 2 |
| 4 | -16.8271 | 0.8 | 1.62004 / 36.3 | element 3 |
| 5 | -119.228 | 0.1 | air |  |
| 6 | infinity | 3.78 | air | stop |
| 7 | -235.358 | 1.54 | 1.883 / 40.8 | element 4 |
| 8 | -20.874 | 2.24 | air |  |
| 9 | -11.476 | 0.8 | 1.5927 / 35.44 | element 5 |
| 10 | 13.496 | 4.41 | 1.8514 / 40.1 | element 6 |
| 11 | -12.514 | 0.25 | air | asphere |
| 12 | -18.8618 | 0.8 | 1.7174 / 29.5 | element 7 |
| 13 | 43.3739 | 13.46 | air |  |
| 14 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.467451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 1.25833 | 8.0981E-05 | 1.6611E-06 | -3.8946E-08 | 5.5366E-10 | 0 |
| 11 | 1.00576 | 2.0837E-04 | 6.3197E-07 | 2.9157E-08 | -4.2712E-10 | 5.2455E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.9 | mm | 0.0916 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
