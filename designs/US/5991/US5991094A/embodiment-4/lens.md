# Camera lens, 5 elements, 35.7 to 68.7 mm, f/5.14 to 9.88

- lens: US5991094A/embodiment-4
- source: US5991094A
- example: TABLE 5 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.7
- f_number: 5.14 to 9.88
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 5 elements and 2 aspheric surfaces. The focal length is 35.7 to 68.7 mm at f/5.14 to 9.88. The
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
| 1 | 35.7 | 5.14 | 9.071 | 11.22204 |
| 2 | 46.1 | 6.62 | 5.806 | 21.04655 |
| 3 | 68.7 | 9.88 | 2.077 | 42.62401 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.647 | 1.25 | 1.8335 / 21 | element 1 |
| 2 | -86.832 | 0.6 | air |  |
| 3 | 18.312 | 2.474 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 12.934 | 4.969 | air |  |
| 5 | 45.051 | 2.858 | 1.48749 / 70.44 | element 3 |
| 6 | -10.814 | 2.051 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -25.517 | 2.405 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -17.825 | 4.595 | air |  |
| 10 | -9.101 | 1 | 1.744 / 44.93 | element 5 |
| 11 | -31.046 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.5829E-04 | -1.4263E-06 | -1.8713E-08 | -1.1403E-10 | 3.0998E-12 |
| 8 | 0 | 7.339E-05 | 2.2545E-06 | 1.0174E-07 | -2.5522E-09 | 2.0689E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.06 | printed | TABLE 5 in text.md |
| f_2 | focal length | position 2 | 46.1 | mm | 0.06 | printed | TABLE 5 in text.md |
| f_3 | focal length | position 3 | 68.7 | mm | 0.06 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The term A8 of surface 8 is printed as 9.10174 x 10E-6. Used here: 0.10174 x 10E-6. All other
  terms start with 0., and only so the rays come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
