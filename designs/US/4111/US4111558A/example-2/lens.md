# Camera lens, 10 elements, 5.5 mm, f/1.6

- lens: US4111558A/example-2
- source: US4111558A
- example: Example II in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 1.6
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide angle objective lens".
It has 10 elements and 1 aspheric surface. The focal length is 5.5 mm at f/1.6, with a half field of
50.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.122 | 2 | 1.72 / 50.2 | element 1, asphere |
| 2 | 15.0209 | 8.48 | air |  |
| 3 | 724.102 | 2.94 | 1.80518 / 25.4 | element 2 |
| 4 | -57.173 | 0.15 | air |  |
| 5 | 23.509 | 0.81 | 1.72 / 50.2 | element 3 |
| 6 | 8.0181 | 5 | air |  |
| 7 | 86.903 | 16 | 1.80518 / 25.4 | element 4 |
| 8 | -19.292 | 0.5 | air |  |
| 9 | -13.368 | 1 | 1.62041 / 60.3 | element 5 |
| 10 | -16.674 | 0.61 | air |  |
| 11 | -10.9555 | 1 | 1.62041 / 60.3 | element 6 |
| 12 | -13.595 | 1.04 | air |  |
| 13 | 72.221 | 5.62 | 1.7725 / 49.7 | element 7 |
| 14 | -16.881 | 2.2 | 1.84666 / 23.9 | element 8 |
| 15 | 18.337 | 0.71 | air |  |
| 16 | 53.719 | 3.88 | 1.64 / 60.2 | element 9 |
| 17 | -14.766 | 0.15 | air |  |
| 18 | 19.712 | 2.15 | 1.6516 / 58.6 | element 10 |
| 19 | -35.597 | 14.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.6612E-05 | -4.6602E-08 | 4.186E-11 | 1.4065E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.022 | printed | Example II in text.md |
| bf | paraxial focus from the last surface |  | 14.97 | mm | 0.033 | printed | Example II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere on surface 1: the formula is missing in the text (it was a picture). The terms A, B, C, D,
  E are taken as the factors of y², y⁴, y⁶, y⁸, y¹⁰, as in other patents of Canon; A is 0.
- Stop: the diaphragm lies in the space D12 between the second and the third group; its exact place
  is not printed.
- The thickness D7 is printed as 1.6. Used: 16.0. With it the focal length is 5.519 and the image
  distance 14.970 (printed 5.5 and 14.97); as printed they are 7.46 and 16.92. In example I the same
  thickness is 18.93.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Surface 1, A6 is used with a minus sign, which the text does not show. With a plus sign the light
  spot is 5 times larger.
