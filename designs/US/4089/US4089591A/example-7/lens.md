# Camera lens, 8 elements, 1 mm, f/1.2

- lens: US4089591A/example-7
- source: US4089591A
- example: Example 7 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 8
elements and 1 aspheric surface. The focal length is 1 mm at f/1.2, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.106481 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.89009 | 0.064575 | 1.56873 / 63.12 | element 1 |
| 2 | 0.98899 | 0.575133 | air |  |
| 3 | 1.6018 | 0.309137 | 1.78443 / 43.9 | element 2 |
| 4 | -2.86893 | 0.002748 | air |  |
| 5 | 0.90087 | 0.273415 | 1.689 / 49.46 | element 3 |
| 6 | -5.1017 | 0.212961 | 1.7847 / 26.08 | element 4 |
| 7 | 0.82618 | 0.229449 | air |  |
| 8 | -28.30325 | 0.054133 | 1.54814 / 45.75 | element 5, asphere |
| 9 | 0.9963 | 0.148386 | air |  |
| 10 | -0.77446 | 0.032975 | 1.7408 / 28.09 | element 6 |
| 11 | 1.18404 | 0.197848 | 1.78831 / 47.37 | element 7 |
| 12 | -0.79703 | 0.002748 | air |  |
| 13 | 1.34773 | 0.122281 | 1.78831 / 47.37 | element 8 |
| 14 | -2.12082 | 0.73079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -1 | -1.0646064E+00 | -6.6980636E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.73079 | mm | 0.001 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 7 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- In the text the front radius of lens L3a carries the label of its rear radius.
- The table was read by an AI from the text of the patent and traced before it was taken.
