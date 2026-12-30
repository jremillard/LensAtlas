# Camera lens, 8 elements, 1 mm, f/1.24

- lens: US4089591A/example-5
- source: US4089591A
- example: Example 5 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.24
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 8
elements and 1 aspheric surface. The focal length is 1 mm at f/1.24, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105435 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.76825 | 0.07029 | 1.61772 / 49.78 | element 1 |
| 2 | 1.0587 | 0.606421 | air |  |
| 3 | 1.52799 | 0.26462 | 1.78831 / 47.37 | element 2 |
| 4 | -4.18431 | 0.002756 | air |  |
| 5 | 0.98508 | 0.239812 | 1.78831 / 47.37 | element 3 |
| 6 | -14.21809 | 0.210869 | 1.71736 / 29.52 | element 4 |
| 7 | 0.85922 | 0.204805 | air |  |
| 8 | -51.95926 | 0.052373 | 1.54814 / 45.75 | element 5, asphere |
| 9 | 0.90368 | 0.162631 | air |  |
| 10 | -0.82289 | 0.041347 | 1.7618 / 26.95 | element 6 |
| 11 | 0.95715 | 0.206734 | 1.78831 / 47.37 | element 7 |
| 12 | -0.81701 | 0.002756 | air |  |
| 13 | 1.46318 | 0.121284 | 1.78831 / 47.37 | element 8 |
| 14 | -2.14293 | 0.71784 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -1 | -1.1482254E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.71784 | mm | 0.001 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 7 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
