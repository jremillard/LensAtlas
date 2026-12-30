# Zoom lens, 6 elements, 28.5 to 88.5 mm, f/4.1 to 7.7

- lens: US5455714A/embodiment-2
- source: US5455714A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 88.5
- f_number: 4.1 to 7.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 6 aspheric
surfaces. The focal length is 28.5 to 88.5 mm at f/4.1 to 7.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.5 | 4.1 | 13.3 | 14.232 | 8.20832 |
| 2 | 50.2 | 6 | 5.9 | 7.365 | 28.85973 |
| 3 | 88.5 | 7.7 | 2 | 2.2 | 66.04097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -366.074 | 1.4 | 1.7545 / 51.57 | element 1, asphere |
| 2 | 30.699 | 1 | air | asphere |
| 3 | 24.261 | 2.2 | 1.84666 / 23.82 | element 2 |
| 4 | 31.802 | d4 | air |  |
| 5 | 16.464 | 1.8 | 1.8335 / 21 | element 3 |
| 6 | 11.941 | 1 | air |  |
| 7 | 13.63 | 4.7 | 1.5817 / 69.75 | element 4, asphere |
| 8 | -22.818 | 1 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -28.037 | 2.8 | 1.84666 / 23.82 | element 5, asphere |
| 11 | -20.959 | 3.3 | air | asphere |
| 12 | -15.69 | 1.1 | 1.67 / 57.07 | element 6 |
| 13 | 619.748 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.9078E-04 | 3.5785E-06 | -2.1912E-08 | 7.5087E-11 | -1.1108E-13 |
| 2 | 0 | -2.9359E-04 | 4.1702E-06 | -2.7005E-08 | 1.0405E-10 | -1.2023E-13 |
| 7 | 0 | -2.8259E-05 | -3.0888E-07 | 1.5259E-08 | -4.2376E-12 | -1.7372E-12 |
| 8 | 0 | 1.8117E-05 | -5.9006E-07 | 2.2844E-08 | -2.7991E-11 | -2.9793E-12 |
| 10 | 0 | 1.1948E-04 | -3.0187E-08 | 5.5602E-08 | -6.5552E-10 | 1.8843E-12 |
| 11 | 0 | 1.0599E-04 | 6.4722E-07 | 8.4444E-09 | 4.393E-10 | -4.3584E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 88.5 | mm | 0.354 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
