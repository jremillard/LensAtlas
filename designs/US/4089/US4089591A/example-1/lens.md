# Camera lens, 10 elements, 1 mm, f/1.251

- lens: US4089591A/example-1
- source: US4089591A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.251
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss Stiftung from the patent "Extremely high speed objective". It has 10
elements and 1 aspheric surface. The focal length is 1 mm at f/1.251, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105431 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2 | 0.08 | 1.6204 | element 1 |
| 2 | 2.9 | 0.03 | air |  |
| 3 | 3.1 | 0.07 | 1.618 | element 2 |
| 4 | 1.05 | 0.59237 | air |  |
| 5 | 1.50065 | 0.132283 | 1.7882 | element 3 |
| 6 | 6.00029 | 0.035 | air |  |
| 7 | 6.00029 | 0.132283 | 1.7882 | element 4 |
| 8 | -4.18398 | 0.002756 | air |  |
| 9 | 0.98494 | 0.239798 | 1.7882 | element 5 |
| 10 | -14.218 | 0.210863 | 1.7173 | element 6 |
| 11 | 0.85915 | 0.204804 | air |  |
| 12 | -51.9475 | 0.052372 | 1.5481 | element 7, asphere |
| 13 | 0.90361 | 0.162631 | air |  |
| 14 | -0.82289 | 0.041346 | 1.7618 | element 8 |
| 15 | 0.95715 | 0.20668 | 1.7882 | element 9 |
| 16 | -0.8168 | 0.002756 | air |  |
| 17 | 1.46297 | 0.121 | 1.7882 | element 10 |
| 18 | -2.14303 | 0.71796 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 12 | -1 | -1.1482231E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.71796 | mm | 0.001 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 11 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- The thickness of the first lens is printed as 0.80000. Used: 0.08. With it the focal length and
  the image distance are the printed ones; with 0.8 the focal length is 1.042.
- The table was read by an AI from the text of the patent and traced before it was taken.
