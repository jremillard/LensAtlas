# Camera lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12

- lens: US5991094A/embodiment-14
- source: US5991094A
- example: TABLE 18 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.8 to 9.12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.8 to 9.12. The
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
| 1 | 36 | 5.8 | 17.679 | 10.0541 |
| 2 | 45.9 | 6.87 | 13.934 | 19.94799 |
| 3 | 58.5 | 9.12 | 11 | 32.54431 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.026 | 1.9 | 1.62017 / 24.01 | element 1, asphere |
| 2 | 14.868 | 3.6 | air | asphere |
| 3 | 74.988 | 3.5 | 1.48749 / 70.44 | element 2 |
| 4 | -10.07 | 1.533 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -10.637 | 1.2 | 1.493 / 58.34 | element 3, asphere |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.581E-04 | 2.7158E-06 | -8.3236E-08 | 8.8213E-11 | 5.208E-11 | -1.5429E-12 |
| 2 | 0 | -4.2544E-04 | 3.5182E-06 | 3.8382E-08 | -4.8088E-10 | -1.0504E-10 | 0 |
| 6 | 0 | 3.2218E-04 | -1.1562E-05 | 4.9764E-07 | -1.1956E-08 | 1.4016E-10 | -6.1299E-13 |
| 7 | 0 | 1.3693E-04 | -1.3115E-06 | -1.9093E-09 | 9.9314E-11 | -3.5176E-13 | -2.9031E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 18 in text.md |
| f_2 | focal length | position 2 | 45.9 | mm | 0.06 | printed | TABLE 18 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.06 | printed | TABLE 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The radius of surface 6 is printed as "-l0.637". Used here: -10.637.
- The table was read by an AI from the text of the patent and traced before it was taken.
