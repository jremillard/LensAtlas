# Camera lens, 4 elements, 35.7 to 66.9 mm, f/5.04 to 9.45

- lens: US5991094A/embodiment-7
- source: US5991094A
- example: TABLE 8 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 66.9
- f_number: 5.04 to 9.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 4 elements and 2 aspheric surfaces. The focal length is 35.7 to 66.9 mm at f/5.04 to 9.45. The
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

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 35.7 | 5.04 | 11.521 | 10.83266 |
| 2 | 46 | 6.5 | 7.413 | 21.71385 |
| 3 | 66.9 | 9.45 | 2.96 | 43.83135 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.709 | 2.016 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 14.987 | 4.5 | air |  |
| 3 | 57.457 | 4.331 | 1.48749 / 70.44 | element 2 |
| 4 | -10.977 | 2.051 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -25.622 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -15.175 | 3.25 | air |  |
| 8 | -8.999 | 1 | 1.70154 / 41.15 | element 4 |
| 9 | -33.232 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.6777E-04 | -3.2082E-07 | -4.8004E-08 | 6.5184E-10 | -2.6099E-12 |
| 6 | 0 | 1.0856E-04 | -1.4254E-06 | 7.8421E-08 | -1.1772E-09 | 7.8719E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.06 | printed | TABLE 8 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.06 | printed | TABLE 8 in text.md |
| f_3 | focal length | position 3 | 66.9 | mm | 0.06 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The second list of aspheric terms is headed r8, but surface 8 is not marked as aspheric. The list
  belongs to surface 6, which is marked.
- The table was read by an AI from the text of the patent and traced before it was taken.
