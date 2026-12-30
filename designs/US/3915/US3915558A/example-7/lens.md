# Camera lens, 8 elements, 1 mm, f/1.4

- lens: US3915558A/example-7
- source: US3915558A
- example: Example 7 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
and one aspheric surface. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.090745 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4168 | 0.06664 | 1.5814 / 40.9 | element 1 |
| 2 | 0.9717 | 0.24624 | air |  |
| 3 | 1.7468 | 0.07661 | 1.4645 / 65.7 | element 2 |
| 4 | 0.8874 | 0.36996 | air |  |
| 5 | 1.2616 | 0.41826 | 1.713 / 53.9 | element 3 |
| 6 | -2.0567 | 0.00144 | air |  |
| 7 | 0.8957 | 0.23761 | 1.713 / 53.9 | element 4 |
| 8 | 1.0042 | 0.18149 | air |  |
| 9 | -3.7242 | 0.13173 | 1.4645 / 65.7 | element 5, asphere |
| 10 | 1.037 | 0.12334 | air |  |
| 11 | -1.7566 | 0.02709 | 1.8467 / 23.8 | element 6 |
| 12 | 0.8323 | 0.23932 | 1.7883 / 47.4 | element 7 |
| 13 | -1.0578 | 0.0017 | air |  |
| 14 | 6.288 | 0.10385 | 1.7883 / 47.4 | element 8 |
| 15 | -1.75655 | 0.98631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | -1 | -7.091477E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.98631 | mm | 0.003 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 9; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
