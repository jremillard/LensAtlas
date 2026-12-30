# Projection zoom lens, 8 elements, 1 to 1.15 mm

- lens: US9323032B2/example-1
- source: US9323032B2
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Variable magnification projection optical system
and projection display apparatus". It has 8 elements with 4 aspheric surfaces. The focal length is 1
to 1.15 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.7 behind surface 6, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.129 | 0.218 | 0.6197631 | 93.944 |
| 2 | 1.1 | not given | not given | 0.716 | 0.117 | 0.6199179 | 93.944 |
| 3 | 1.15 | not given | not given | 0.97 | 0.067 | 0.6198738 | 93.944 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.079 | 0.254 | 1.491 / 57.58 | asphere |
| 2 | -7.672 | 0.263 | air | asphere |
| 3 | -1.7 | 0.061 | 1.5317 / 48.84 |  |
| 4 | 0.93 | 1.1 | air |  |
| 5 | 2.338 | 0.206 | 1.7234 / 37.95 |  |
| 6 | -4.822 | 1.85 | air |  |
| 7 | 53.692 | 0.288 | 1.5891 / 61.14 |  |
| 8 | -0.934 | 0.056 | 1.8467 / 23.78 |  |
| 9 | -1.884 | d9 | air |  |
| 10 | -2.429 | 0.152 | 1.491 / 57.58 | asphere |
| 11 | -1.969 | 0.127 | air | asphere |
| 12 | -2.415 | 0.066 | 1.5317 / 48.84 |  |
| 13 | 1.182 | 0.632 | 1.623 / 58.16 |  |
| 14 | -1.381 | d14 | air |  |
| 15 | infinity | 1.336 | 1.5163 / 64.14 | plane plate |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 52.0161 | -4.79914E-02 | 6.45236E-01 | -1.07058E+00 | 2.09922E+00 | -2.50935E+00 | 8.87294E-01 | 1.5144E+00 | 2.11514E-02 | -7.31635E+00 | 1.20118E+01 | -5.27243E+00 | -4.77057E+00 | 5.77054E+00 | -1.48087E+00 |
| 2 | 90.7458 | -5.09153E-02 | 3.81013E-01 | 9.1908E-01 | -2.18988E+00 | -1.48984E+01 | 8.30144E+01 | -1.59543E+02 | 9.02026E+01 | 1.44943E+02 | -3.05249E+02 | 2.58477E+02 | -1.47821E+02 | 7.50697E+01 | -2.29991E+01 |
| 10 | 0 | 0 | -2.83917E-02 | 3.64681E-03 | 2.87576E-02 | 6.57389E-01 | 1.1334E-01 | -1.17478E+00 | -1.3495E+00 | 1.39867E+00 | 5.39309E+00 | 4.36768E-01 | -9.1998E+00 | -3.16916E+00 | 9.72641E+00 |
| 11 | 0 | 0 | 1.52188E-01 | -1.23676E-01 | 4.75817E-01 | 1.91484E-01 | -2.81423E-01 | -3.17392E-01 | 3.14209E-01 | 1.02496E+00 | 1.0826E+00 | -1.52398E+00 | -4.52844E+00 | 1.59147E+00 | 6.33833E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
