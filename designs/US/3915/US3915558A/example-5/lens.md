# Camera lens, 9 elements, 1 mm, f/1.4

- lens: US3915558A/example-5
- source: US3915558A
- example: Example 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 9 elements
and one aspheric surface. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.108 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.171 | 0.066 | 1.623 | element 1 |
| 2 | 0.783 | 0.194 | air |  |
| 3 | 2.351 | 0.102 | 1.617 | element 2 |
| 4 | 1.426 | 0.293 | air |  |
| 5 | 1.253 | 0.539 | 1.713 | element 3 |
| 6 | -0.795 | 0.066 | 1.749 | element 4 |
| 7 | -1.688 | 0.002 | air |  |
| 8 | 0.777 | 0.173 | 1.731 | element 5 |
| 9 | 0.916 | 0.216 | air |  |
| 10 | -4.71 | 0.05 | 1.461 | element 6, asphere |
| 11 | 0.968 | 0.167 | air |  |
| 12 | -1.31 | 0.05 | 1.847 | element 7 |
| 13 | 1.31 | 0.2 | 1.788 | element 8 |
| 14 | -0.979 | 0.002 | air |  |
| 15 | 6.916 | 0.11 | 1.788 | element 9 |
| 16 | -1.6943 | 0.98739 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1 | -9.081288E-01 | 1.290644E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.98739 | mm | 0.003 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 10; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
