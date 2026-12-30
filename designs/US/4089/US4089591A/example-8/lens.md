# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US4089591A/example-8
- source: US4089591A
- example: Example 8 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 7
elements and 1 aspheric surface. The focal length is 1 mm at f/1.2, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.238586 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.19539 | 0.063439 | 1.68893 / 31.17 | element 1 |
| 2 | 0.97859 | 0.60543 | air |  |
| 3 | 1.4434 | 0.270306 | 1.78831 / 47.37 | element 2 |
| 4 | -3.52283 | 0.002758 | air |  |
| 5 | 1.00005 | 0.477172 | 1.78831 / 47.37 | element 3 |
| 6 | 0.95092 | 0.193075 | air |  |
| 7 | -9.10709 | 0.048269 | 1.52341 / 51.47 | element 4, asphere |
| 8 | 0.90426 | 0.147565 | air |  |
| 9 | -0.91722 | 0.03034 | 1.84666 / 23.82 | element 5 |
| 10 | 0.83541 | 0.217899 | 1.78831 / 47.37 | element 6 |
| 11 | -0.82929 | 0.002758 | air |  |
| 12 | 1.24989 | 0.121362 | 1.78831 / 47.37 | element 7 |
| 13 | -2.49393 | 0.72236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | -1 | -9.9546189E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.72236 | mm | 0.001 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 6 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- Some glasses and radii are damaged in the description; they are taken from the claim. The rear
  radius of lens L6 is -0.82929 in the description and -0.822929 in the claim; the first one gives
  the printed focal length and image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
