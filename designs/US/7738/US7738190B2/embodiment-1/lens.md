# Wide projection lens with a folding mirror, 10 elements

- lens: US7738190B2/embodiment-1
- source: US7738190B2
- example: Tables 1 to 3 in text.md
- type: projection lens, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -4.35119
- f_number: 2.5
- half_field_deg: 69.3
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens for rear projection: a convex aspheric mirror throws the picture onto the
screen, a lens group of nine elements feeds the mirror. The screen is on the side of surface 1, the
display behind the last surface. By Meistream International Optical Ltd., from the patent "Optical
engine and wide angle projection lens module thereof".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.
- The light travels to the left behind the mirror. All spaces and radii of the lenses are therefore
  turned round against the table of the patent, which counts them the other way.

## System

- Object at a distance of 580 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.3 degrees.
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 185.294 | 0 | mirror |  |
| 2 | sphere | infinity | -50 | air |  |
| 3 | sphere | -42.797 | -3 | 1.62296 / 58.02 |  |
| 4 | sphere | -22 | -3.5 | 1.491756 / 57.44 | cemented |
| 5 | even asphere | -10.062 | -31.968 | air |  |
| 6 | sphere | -267.259 | -1.5 | 1.7725 / 49.62 |  |
| 7 | sphere | -6.135 | -5.2 | 1.62004 / 36.37 | cemented |
| 8 | sphere | 25.162 | -1.5 | 1.7725 / 49.62 | cemented |
| 9 | sphere | 38.12 | -4.719 | air | stop |
| 10 | sphere | 33.5482 | -1.8 | 1.713 / 53.83 |  |
| 11 | sphere | 656.534 | -0.812 | air |  |
| 12 | sphere | 34.162 | -4.33 | 1.497 / 81.61 |  |
| 13 | sphere | 12.895 | -0.147 | air |  |
| 14 | sphere | -110.286 | -7.906 | 1.497 / 81.61 |  |
| 15 | sphere | 17.386 | -0.147 | air |  |
| 16 | sphere | -77.574 | -8.937 | 1.497 / 81.61 |  |
| 17 | sphere | 16.662 | -1.6 | 1.80518 / 25.36 | cemented |
| 18 | sphere | 119.663 | -0.147 | air |  |
| 19 | sphere | -32.5 | -5.22 | 1.497 / 81.61 |  |
| 20 | sphere | 234.781 | -2.2 | air |  |
| 21 | sphere | infinity | -18.486 | 1.5168 / 64.17 |  |
| 22 | sphere | infinity | -0.84 | air |  |
| 23 | sphere | infinity | -1.05 | 1.48749 / 70.41 |  |
| 24 | sphere | infinity | -1.11 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -38.766129 | -1.866192E-08 | 9.526963E-13 | -2.852074E-17 | 4.292796E-22 | -2.327975E-27 |
| 5 | -0.663836 | -3.00057E-05 | 2.916595E-07 | -2.135367E-09 | 6.889318E-12 | -1.00563E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | -4.35119 | mm | 0.013 | printed | Tables 1 to 3 in text.md |
| image | distance of the image from the last surface | object at the printed distance | -1.11 | mm | 0.2 | printed | Tables 1 to 3 in text.md |
| magnification | magnification | object at the printed distance | -0.007018084 |  | 2e-05 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the data as a list from a lens design program: glass names, focal length
  -4.35119, magnification -0.007018084 at 550 nm. Both follow. The indices here are those of the
  glass catalogs for N-SK15, acrylic, N-LAF34, F2 (table 1: N-F2), N-LAK8, N-PK52, N-SF6, N-BK7 and
  N-FK5.
- The text gives the curvature of the mirror as +0.005396844, table 1 as -0.00539 and table 3 the
  radius -185.294. The minus sign belongs to it; the higher terms have the printed signs. So the
  largest picture height is 1645 mm, 142.5 times 11.5 mm, without distortion. With the plus sign it
  would be 7100 mm.
- Table 3 prints the conic constants one line too high: -38.766 belongs to surface 1. For surface 5
  table 3 has -0.8938386 and the text -0.663836. The value of the text gives the sharp picture
  without distortion and is used.
- The half field is calculated from the picture height of 1639 mm, the distance of 580 mm and the
  printed place of the entrance pupil.
- The table was read by an AI from the text of the patent and traced before it was taken.
