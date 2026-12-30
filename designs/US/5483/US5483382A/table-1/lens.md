# Projection lens for a liquid crystal panel on an overhead projector

- lens: US5483382A/table-1
- source: US5483382A
- example: Table I
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A Tessar-type projection lens (a positive lens, a negative lens and a cemented doublet) with a large
acrylic Fresnel lens close to the display panel. The space between the first two lenses changes for
focusing from 4 to 10 feet. The table runs from the screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1706 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter 35.32462.
- Field: object heights up to 700.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.82133 | 7.50184 | 1.57250 / 57.54848 | surface S2 in the patent |
| 2 | -1112.9981 | 10.27072 | air | surface S3 in the patent |
| 3 | -99.73322 | 2.69314 | 1.58144 / 40.85149 | surface S4 in the patent |
| 4 | 75.04693 | 8.70928 | air | surface S5 in the patent |
| 5 | -274.0599 | 2.81867 | 1.51742 / 52.19566 | surface S6 in the patent |
| 6 | 62.88152 | 9.99902 | 1.60738 / 56.65632 | surface S7 in the patent |
| 7 | -73.82133 | 289.33 | air | surface S8 in the patent |
| 8 | infinity | 3.9878 | 1.49177 / 56.01934 | surface S9 in the patent |
| 9 | -46.72718 | 10.4902 | air | surface S10 in the patent, Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 9 | -1.01435 | 7.11E-03 | -2.6576E-08 | 4.1592E-14 | 1.5503E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | optical power of surfaces 1 to 7 | in air | 0.0037 | 1/mm | 5e-05 | printed | text, paragraph 4 |
| power_G1 | optical power of the cemented doublet, surfaces 5 to 7 | in air | 0.00825 | 1/mm | 2e-05 | printed | text, paragraph 4 |
| power_G2 | optical power of the negative lens, surfaces 3 and 4 | in air | -0.01365 | 1/mm | 2e-05 | printed | text, paragraph 4 |
| power_G3 | optical power of the first lens, surfaces 1 and 2 | in air | 0.00783 | 1/mm | 2e-05 | printed | text, paragraph 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it at the negative lens. The table has the entrance pupil 17.09756 mm behind
  surface 1, and that is exactly the image of surface 3 through the first lens.
- The Fresnel lens is listed as a smooth surface with the shape that its grooves imitate. Its first
  term P1 belongs to r².
- Image distance: with the object 1706 mm in front of surface 1 the paraxial image lies 11.7 mm
  behind the last surface, the panel at the printed 10.49 mm. That is a compromise for the whole
  field or a small difference of the object distance, 0.4 % of the way behind the lens.
- Object distance: the table does not say whether it counts from the entrance pupil or from surface
  1; surface 1 is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
