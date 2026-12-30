# Camera lens, 3 elements, 36 to 58.5 mm, f/5.9 to 9.57

- lens: US5991094A/embodiment-9
- source: US5991094A
- example: TABLE 12 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.9 to 9.57
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.9 to 9.57. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.9 | 6.361 | 13.52619 |
| 2 | 46 | 7.53 | 3.903 | 25.34534 |
| 3 | 58.5 | 9.57 | 2 | 40.19494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.073 | 7.116 | 1.51178 / 69.07 | element 1, asphere |
| 2 | -8.333 | 1 | air | asphere |
| 3 | infinity | d3 | air | stop |
| 4 | -16.84 | 5 | 1.62017 / 24.01 | element 2, asphere |
| 5 | -18.754 | 3.4 | air | asphere |
| 6 | -6.789 | 3.349 | 1.6398 / 34.55 | element 3 |
| 7 | -14.252 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.0176E-04 | 6.6872E-06 | -1.1529E-06 | 2.3216E-08 | -2.0129E-09 | 1.7255E-10 | 0 |
| 2 | 0 | 3.9318E-07 | -2.0835E-06 | 3.116E-07 | -1.5213E-08 | -5.1514E-10 | 4.6299E-11 | 0 |
| 4 | 0 | 1.7577E-04 | 1.5346E-07 | 2.0743E-07 | -1.4592E-09 | -1.4056E-10 | 2.2878E-12 | 6.0774E-14 |
| 5 | 0 | -9.7056E-05 | 3.9243E-06 | -1.9724E-07 | 1.9476E-09 | 4.9383E-11 | -1.0674E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 12 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.06 | printed | TABLE 12 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.06 | printed | TABLE 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The ε of surfaces 2 and 5 is printed as "0.10000 x 1", with the last 0 lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
