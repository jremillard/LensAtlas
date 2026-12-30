# Camera lens, 8 elements, 1 mm, f/1.21

- lens: US4089591A/example-6
- source: US4089591A
- example: Example 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.21
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 8
elements and 1 aspheric surface. The focal length is 1 mm at f/1.21, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.080087 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.57624 | 0.057607 | 1.62299 / 58.06 | element 1 |
| 2 | 0.97577 | 0.597141 | air |  |
| 3 | 1.42875 | 0.271172 | 1.78831 / 47.37 | element 2 |
| 4 | -3.96903 | 0.00562 | air |  |
| 5 | 0.98993 | 0.321753 | 1.78831 / 47.37 | element 3 |
| 6 | -2.34756 | 0.160174 | 1.7283 / 28.68 | element 4 |
| 7 | 0.76948 | 0.244476 | air |  |
| 8 | -3.69407 | 0.061822 | 1.60859 / 46.46 | element 5, asphere |
| 9 | 1.87809 | 0.147529 | air |  |
| 10 | -0.73689 | 0.044961 | 1.7847 / 26.08 | element 6 |
| 11 | 1.83793 | 0.185465 | 1.78831 / 47.37 | element 7 |
| 12 | -0.74765 | 0.00281 | air |  |
| 13 | 1.50255 | 0.122238 | 1.78831 / 47.37 | element 8 |
| 14 | -2.10716 | 0.73146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -1 | -1.2093393E+00 | -1.4253367E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.73146 | mm | 0.001 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 7 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
