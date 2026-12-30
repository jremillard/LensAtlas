# Camera lens, 9 elements, 1 mm, f/1.5

- lens: US3915558A/example-4
- source: US3915558A
- example: Example 4 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 9 elements
and one aspheric surface. The focal length is 1 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0915 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.65 | 0.067 | 1.626 | element 1 |
| 2 | 0.79 | 0.136 | air |  |
| 3 | 1.237 | 0.09 | 1.459 | element 2 |
| 4 | 0.891 | 0.4705 | air |  |
| 5 | 1.164 | 0.537 | 1.742 | element 3 |
| 6 | -0.738 | 0.061 | 1.773 | element 4 |
| 7 | -1.771 | 0.0025 | air |  |
| 8 | 0.827 | 0.1045 | 1.73 | element 5 |
| 9 | 1.015 | 0.183 | air |  |
| 10 | -3.625 | 0.0525 | 1.492 | element 6, asphere |
| 11 | 0.832 | 0.183 | air |  |
| 12 | -1.216 | 0.035 | 1.847 | element 7 |
| 13 | 1.04 | 0.2145 | 1.787 | element 8 |
| 14 | -1.04 | 0.002 | air |  |
| 15 | 3.735 | 0.097 | 1.788 | element 9 |
| 16 | -1.7114 | 0.9863 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1 | -6.992761E-01 | -3.370715E-03 | -6.551471E-04 | -1.426178E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.9863 | mm | 0.003 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 10; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
