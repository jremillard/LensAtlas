# Camera lens, 10 elements, 1 mm, f/1.251

- lens: US4089591A/example-2
- source: US4089591A
- example: Example 2 in text.md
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
- Stop: 0.10541 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8925 | 0.15481 | 1.5481 | element 1 |
| 2 | 12.616 | 0.02489 | air |  |
| 3 | 14.218 | 0.0703 | 1.6177 | element 2 |
| 4 | 1.04932 | 0.63893 | air |  |
| 5 | 1.51081 | 0.1775 | 1.775 | element 3 |
| 6 | 5.9144 | 0.04 | air |  |
| 7 | 6.06707 | 0.16525 | 1.795 | element 4 |
| 8 | -4.21976 | 0.002756 | air |  |
| 9 | 0.98495 | 0.2398 | 1.7882 | element 5 |
| 10 | -14.218 | 0.21082 | 1.717 | element 6 |
| 11 | 0.85877 | 0.20481 | air |  |
| 12 | -51.97363 | 0.05237 | 1.5481 | element 7, asphere |
| 13 | 0.90361 | 0.16263 | air |  |
| 14 | -0.82289 | 0.04135 | 1.7618 | element 8 |
| 15 | 0.95715 | 0.20668 | 1.7882 | element 9 |
| 16 | -0.8168 | 0.00276 | air |  |
| 17 | 1.46297 | 0.12128 | 1.7882 | element 10 |
| 18 | -2.14263 | 0.71796 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 12 | -1 | -1.1482231E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.71796 | mm | 0.001 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A radius (surface 5) is printed as 1.51031 in the description and 1.51081 in the claim. With
  1.51081 the image distance is 0.71784, with 1.51031 it is 0.71755 (printed 0.71796).
- Stop: the text says that the diaphragm belongs in the central space s34.
- Asphere: the table of the lens gives surface 11 as a sphere; the text then gives it an aspheric
  shape P = H²/(2 R4) + c2 H⁴ + c3 H⁶, which is a parabola (K = -1) with higher terms. It is used
  here. Without it the light at the edge of the opening crosses the axis 0.17 to 0.24 in front of
  the focus, with it at most 0.008.
- The table was read by an AI from the text of the patent and traced before it was taken.
