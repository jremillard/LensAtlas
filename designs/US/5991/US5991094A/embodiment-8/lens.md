# Camera lens, 5 elements, 34.8 to 64 mm, f/5.05 to 9.39

- lens: US5991094A/embodiment-8
- source: US5991094A
- example: TABLE 9 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.8 to 64
- f_number: 5.05 to 9.39
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 5 elements and 2 aspheric surfaces. The focal length is 34.8 to 64 mm at f/5.05 to 9.39. The
table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 34.8 | 5.05 | 9.202 | 10.88609 |
| 2 | 44.9 | 6.55 | 5.651 | 21.34793 |
| 3 | 64 | 9.39 | 2.012 | 41.04587 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.5 | 1.25 | 1.8335 / 21 | element 1 |
| 2 | -34.49 | 0.6 | air |  |
| 3 | 22.943 | 2.329 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 15.004 | 5 | air |  |
| 5 | 54.517 | 3 | 1.4931 / 83.58 | element 3 |
| 6 | -11.22 | 2.051 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -22.257 | 3 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -16.456 | 3.786 | air |  |
| 10 | -8.172 | 1 | 1.744 / 44.9 | element 5 |
| 11 | -20.205 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.5254E-04 | -1.7824E-06 | 7.0671E-08 | -3.6621E-09 | 5.334E-11 |
| 8 | 0 | 1.5626E-04 | -2.2856E-06 | 1.6229E-07 | -2.9959E-09 | 2.3499E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.8 | mm | 0.06 | printed | TABLE 9 in text.md |
| f_2 | focal length | position 2 | 44.9 | mm | 0.06 | printed | TABLE 9 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.06 | printed | TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
