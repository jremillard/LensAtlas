# Camera lens, 5 elements, 35.7 to 68.6 mm, f/4.98 to 9.57

- lens: US5991094A/embodiment-2
- source: US5991094A
- example: TABLE 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.6
- f_number: 4.98 to 9.57
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 5 elements and 2 aspheric surfaces. The focal length is 35.7 to 68.6 mm at f/4.98 to 9.57. The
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
| 1 | 35.7 | 4.98 | 8.069 | 11.00016 |
| 2 | 46 | 6.42 | 5.259 | 20.63006 |
| 3 | 68.6 | 9.57 | 2.05 | 41.76569 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.096 | 1.25 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 18.946 | 0.6 | air |  |
| 3 | 17.549 | 1.6 | 1.84666 / 23.83 | element 2 |
| 4 | 11.888 | 5 | air |  |
| 5 | 37.729 | 2.067 | 1.5168 / 64.2 | element 3 |
| 6 | -10.589 | 2.05 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -25.103 | 2 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -26.998 | 4.928 | air |  |
| 10 | -7.032 | 1 | 1.65844 / 50.85 | element 5 |
| 11 | -14.699 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.7216E-04 | -1.9014E-06 | 5.6135E-08 | -3.0319E-09 | 3.943E-11 |
| 8 | 0 | 2.3048E-04 | -5.6151E-06 | 4.1478E-07 | -9.7333E-09 | 9.6996E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.06 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.06 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.06 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
