# Zoom lens, 10 elements, 3.7995 to 95.672 mm, f/1.65 to 3.43

- lens: US6342973B1/example-3
- source: US6342973B1
- example: Numerical example 3, tables 7 to 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7995 to 95.672
- f_number: 1.65 to 3.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 3.7995 to 95.672 mm at f/1.65 to 3.43. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7995 | 1.65 | 1.1 | 37.5453 | 10.8683 | 5.6371 | 6.498689 |
| 2 | 34.7895 | 2.3 | 30.5066 | 8.1386 | 5.0614 | 11.4439 | 6.385769 |
| 3 | 95.672 | 3.43 | 36.6956 | 1.9496 | 12.3798 | 4.1255 | 6.54709 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.85 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 36 | 5.05 | 1.48749 / 70.2 | element 2 |
| 3 | -167 | 0.2 | air |  |
| 4 | 31.7 | 3.23 | 1.6968 / 55.6 | element 3 |
| 5 | 89 | d5 | air |  |
| 6 | 103.55 | 0.74 | 1.834 / 37.3 | element 4 |
| 7 | 6.3 | 2.63 | air |  |
| 8 | -14.36 | 0.71 | 1.51742 / 52 | element 5 |
| 9 | 7.991 | 2.53 | 1.84666 / 23.8 | element 6 |
| 10 | 83.85 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 16.49 | 2.24 | 1.58547 / 59.6 | element 7, asphere |
| 13 | -493 | d13 | air |  |
| 14 | 28.65 | 2.45 | 1.58547 / 59.6 | element 8, asphere |
| 15 | -13.5 | 1.86 | 1.84666 / 23.8 | element 9 |
| 16 | 30 | 3.8 | 1.72342 / 38 | element 10 |
| 17 | -13.69 | d17 | air |  |
| 18 | infinity | 1.2 | 1.5168 / 64.4 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.23785E-05 | -1.1138E-07 | -2.49928E-09 | 4.19717E-11 |
| 14 | 0 | -1.66571E-04 | -6.73292E-07 | 7.01635E-09 | -3.0224E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7995 | mm | 0.0152 | printed | Numerical example 3, tables 7 to 9, in text.md |
| f_2 | focal length | position 2 | 34.7895 | mm | 0.139 | printed | Numerical example 3, tables 7 to 9, in text.md |
| f_3 | focal length | position 3 | 95.672 | mm | 0.383 | printed | Numerical example 3, tables 7 to 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** the traced focal lengths are 0.3 to 0.6 % shorter than the printed ones and
  the image moves by 0.16 mm over the zoom range, so one number is probably misprinted; which one
  cannot be told.
- Numerical example 4 is left out: its printed numbers give 70 mm instead of 33.5 mm in the middle
  position, so at least two of them are misprinted.
- The table was read by an AI from the text of the patent and traced before it was taken.
