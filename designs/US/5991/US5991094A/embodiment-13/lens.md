# Camera lens, 3 elements, 36 to 68.5 mm, f/5.4 to 10.28

- lens: US5991094A/embodiment-13
- source: US5991094A
- example: TABLE 17 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: 5.4 to 10.28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 68.5 mm at f/5.4 to 10.28. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.4 | 16.116 | 10.87006 |
| 2 | 45.9 | 6.89 | 12.426 | 20.91502 |
| 3 | 68.5 | 10.28 | 8 | 43.84014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.284 | 2.531 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 10.517 | 4.5 | air | asphere |
| 3 | 52.41 | 3.41 | 1.48749 / 70.44 | element 2 |
| 4 | -10.018 | 1.533 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -10.304 | 0.8 | 1.51178 / 69.07 | element 3, asphere |
| 7 | -54.368 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4523E-04 | 3.5969E-06 | -1.8748E-07 | 4.1923E-10 | 7.7293E-11 | -1.254E-12 |
| 2 | 0 | -3.1344E-04 | 3.4395E-07 | 3.6539E-08 | -4.6741E-10 | -1.0495E-10 | 0 |
| 6 | 0 | 4.2752E-04 | -9.7585E-06 | 1.3792E-07 | 7.6947E-10 | -3.7263E-11 | 2.6329E-13 |
| 7 | 0 | 2.2755E-04 | -3.7558E-06 | 2.8305E-08 | 1.2918E-10 | -3.3933E-12 | 1.4544E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 17 in text.md |
| f_2 | focal length | position 2 | 45.9 | mm | 0.06 | printed | TABLE 17 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.06 | printed | TABLE 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
