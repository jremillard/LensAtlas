# Wide-angle lens, 6 elements, 2.84 mm, f/2.4

- lens: US12674967B1/example-4
- source: US12674967B1
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.4
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by an independent inventor from a patent on compact wide-angle lenses. It has 6
elements and 9 aspheric surfaces. The focal length is 2.84 mm at f/2.4, with a half field of 86
degrees.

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
- Half field: 86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.43118 | 0.7496944 | 1.497103 / 81.55958 | element 1, asphere |
| 2 | 1.859541 | 2.107257 | air | asphere |
| 3 | -5.726422 | 1.45078 | 1.634086 / 23.177698 | element 2, asphere |
| 4 | -5.1444 | -0.0337104 | air | asphere |
| 5 | infinity | 0.1540693 | air |  |
| 6 | 12.07121 | 2.057591 | 1.56907 / 71.306648 | element 3 |
| 7 | -3.277563 | 0.6212074 | air |  |
| 8 | 26.86238 | 0.4961095 | 1.634086 / 23.177698 | element 4, asphere |
| 9 | 3.062624 | 3.031569 | 1.536497 / 55.980688 | element 5, asphere |
| 10 | -3.560068 | 0.2854363 | air | asphere |
| 11 | 8.869586 | 0.9278943 | 1.634086 / 23.177698 | element 6, asphere |
| 12 | 3.445087 | 0.5 | air | asphere |
| 13 | infinity | 0.5 | 1.516797 / 64.212351 | filter |
| 14 | infinity | 1.359374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.370966E-03 | 6.41E-05 | 0 |
| 2 | -0.6127859 | 1.128612E-03 | 4.39939E-04 | 0 |
| 3 | 0 | 1.001709E-03 | 1.126555E-03 | 0 |
| 4 | 0 | 9.213857E-03 | 1.73125E-03 | 0 |
| 8 | 0 | 2.801077E-03 | 0 | 0 |
| 9 | 0.02525233 | -2.295228E-03 | 0 | 0 |
| 10 | 0 | 3.538603E-03 | 4.87661E-04 | 0 |
| 11 | 0 | -2.7668032E-02 | 7.05803E-04 | 3.78E-05 |
| 12 | 0 | 3.1066949E-02 | 1.629829E-03 | -7.53E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0134 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths of the groups: front -6.3, middle 3.91, cemented pair 6.95, rear -9.45 mm.
  Image circle 6.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
