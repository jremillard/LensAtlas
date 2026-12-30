# Camera lens, 9 elements, 1 mm, f/1.5

- lens: US3915558A/example-3
- source: US3915558A
- example: Example 3 in text.md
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
- Stop: 0.093 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.368 | 0.0667 | 1.662 | element 1 |
| 2 | 0.912 | 0.1425 | air |  |
| 3 | 1.588 | 0.0672 | 1.435 | element 2 |
| 4 | 0.802 | 0.4096 | air |  |
| 5 | 1.129 | 0.6026 | 1.721 | element 3 |
| 6 | -0.723 | 0.0687 | 1.73 | element 4 |
| 7 | -1.88 | 0.0014 | air |  |
| 8 | 0.842 | 0.0945 | 1.731 | element 5 |
| 9 | 1.017 | 0.186 | air |  |
| 10 | -2.439 | 0.0455 | 1.516 | element 6, asphere |
| 11 | 1.086 | 0.1476 | air |  |
| 12 | -1.205 | 0.0343 | 1.847 | element 7 |
| 13 | 1.3 | 0.2574 | 1.788 | element 8 |
| 14 | -0.84 | 0.002 | air |  |
| 15 | 2.68 | 0.1 | 1.788 | element 9 |
| 16 | -3.65657 | 1.0336 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 10 | -1 | -6.816726E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.0336 | mm | 0.003 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 10; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Radius R2 (surface 3) is printed as 1.558. Used: 1.588. With it the focal length is 1.0000 and the
  image distance is the printed one; with the printed one they are 1.0009 and 1.0278.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
