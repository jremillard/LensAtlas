# Short telephoto relay lens for a grating scale position sensor, 9x

- lens: US6762889B2/table-1
- source: US6762889B2
- example: Table 1, in text.md
- type: relay
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.85
- reading: AI

## Description

Reads a fine grating scale to measure positions. Two equal aspheric lenses back to back pick up the
light of the grating, and two small strong negative lenses spread it, so the image is 9 times larger
although the whole path is only 55 mm long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are printed without a wavelength. 1.510 is BK7 at about 850 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.995 from surface 1.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.2 | 1.597 |  |
| 2 | -10.9777919269 | 0.805 | air | asphere |
| 3 | 10.9777919269 | 2.2 | 1.597 | asphere |
| 4 | infinity | 13.25 | air |  |
| 5 | -5.540166205 | 2 | 1.51 |  |
| 6 | 5.540166205 | 3.38 | air |  |
| 7 | -5.540166205 | 2 | 1.51 |  |
| 8 | 5.540166205 | 11.839 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.542929 | 4.4947E-06 | 4.49161E-08 |
| 3 | -0.542929 | -4.4947E-06 | -4.49161E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -9 |  | 0.4 | printed | the text asks for a magnification of 9 or more |
| bf | image distance |  | 11.839 | mm | 0.7 | printed | from the positions 42.83 and 54.669 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the place of each surface (Zvx); the thicknesses are the differences. The column
  "Curvature" holds curvatures (1/mm), although the text calls them radii; they were turned into
  radii.
- S is the shape factor 1 + K, so K = -0.542929. The two aspheric lenses are mirror images, but the
  table prints the same signs for both. With the signs as printed at the second lens, a single lens
  makes a point from parallel light within 0.03 waves; with the other sign 0.8 waves. So the terms
  of the first lens were turned around.
- With the printed object distance of 16.995 the image is at 11.22 and the magnification 8.6. An
  object 0.008 mm nearer gives the printed image distance and a magnification of 9.00.
- The path is folded by a flat mirror in the space behind surface 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
