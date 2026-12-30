# Camera lens, 3 elements, 4.5 mm, f/2.4

- lens: US6927925B2/embodiment-1
- source: US6927925B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.4
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus for phones and small cameras, from the patent "Imaging optical system".
Three aspheric lenses, with the stop between the first and the second. The design is meant to stay
sharp even if the lenses are not mounted exactly.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.55 | 1.07 | 1.5256 / 56.4 | element 1, asphere |
| 2 | 3.6 | 0.22 | air | asphere |
| 3 | infinity | 0.47 | air | stop |
| 4 | -1.43 | 1.08 | 1.6889 / 31.1 | element 2, asphere |
| 5 | -2.12 | 0.1 | air | asphere |
| 6 | 4.87 | 2.11 | 1.5256 / 56.4 | element 3, asphere |
| 7 | -25.72 | 1.51 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0.35003 | -2.4605E-04 |
| 2 | 8.3062 | 8.0001E-03 |
| 4 | 1.0099 | 3.2457E-02 |
| 5 | -0.64049 | 8.6965E-04 |
| 6 | -0.9971 | -9.1569E-04 |
| 7 | -0.00035117 | -5.0615E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.03 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.51 | mm | 0.01 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed with two decimals. The focal length from the table is 4.522 mm; the ratios
  f1/f, f23/f and f1/f23 printed in the text (0.97, 2.01, 0.48) follow within 1 percent.
- Image height 3.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
