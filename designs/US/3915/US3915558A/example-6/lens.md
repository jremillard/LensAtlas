# Camera lens, 8 elements, 1 mm, f/1.3

- lens: US3915558A/example-6
- source: US3915558A
- example: Example 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
and one aspheric surface. The focal length is 1 mm at f/1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.87 | 0.065 | 1.575 | element 1 |
| 2 | 0.961 | 0.295 | air |  |
| 3 | 1.495 | 0.084 | 1.509 | element 2 |
| 4 | 0.92 | 0.365 | air |  |
| 5 | 1.341 | 0.39 | 1.713 | element 3 |
| 6 | -2.047 | 0.001 | air |  |
| 7 | 0.805 | 0.24 | 1.713 | element 4 |
| 8 | 0.825 | 0.24 | air |  |
| 9 | -6.005 | 0.065 | 1.509 | element 5, asphere |
| 10 | 1.41 | 0.1 | air |  |
| 11 | -1.508 | 0.06 | 1.847 | element 6 |
| 12 | 0.92 | 0.24 | 1.788 | element 7 |
| 13 | -0.979 | 0.01 | air |  |
| 14 | 25.4 | 0.095 | 1.788 | element 8 |
| 15 | -1.68068 | 0.99105 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 9 | -1 | -8.665382E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.99105 | mm | 0.003 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 9; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
