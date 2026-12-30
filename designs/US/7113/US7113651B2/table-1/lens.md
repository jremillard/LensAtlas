# Plastic objective of a miniature microscope array, NA 0.6, 7x

- lens: US7113651B2/table-1
- source: US7113651B2
- example: Table 1 (FIG. 2), in text.md
- type: miniature microscope objective
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

One of the many tiny lenses of an array microscope, by DMetrix. Dozens of them stand side by side
and scan a whole tissue slide at once. Each has three plastic lenses, is about 1.6 mm wide and
images through the cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent only names the materials. The indexes at the d line (587.6 nm) are those of the glass
  catalogs: BK7 1.5168, COC 1.5337.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.15 from surface 1, in a medium 1.5168/64.17.
- Stop: surface 5.
- Aperture: 1.45 mm diameter at the stop.
- Field: object heights up to 0.12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | gap between the cover glass and the lens |
| 2 | -1.895 | 1.004 | 1.5337/56.3 | cyclic olefin copolymer (COC) |
| 3 | -0.752 | 0.05 | air | asphere |
| 4 | 1.732 | 1.938 | 1.5337/56.3 | cyclic olefin copolymer (COC), asphere |
| 5 | -1.646 | 2.437 | air | stop, asphere |
| 6 | -0.669 | 1 | 1.5337/56.3 | cyclic olefin copolymer (COC) |
| 7 | -1.507 | 2.414 | air | asphere |

Materials are index / Abbe number from catalogs, not from the patent.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.226 | 0 | 0 | 0 |
| 4 | -2.568 | 0 | 0 | 0 |
| 5 | 0 | 2.32E-02 | 2.57E-02 | -8.7E-03 |
| 7 | 1.01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -7.075 |  | 0.06 | printed | image diameter 1.698 divided by object diameter 0.240 |
| bf | distance from the last surface to the image |  | 2.414 | mm | 0.05 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes were not printed. With them the ray through the middle of the stop from the edge of
  the object ends at a height of 0.849 mm, which is the printed image diameter of 1.698 mm to 1 µm,
  and the rays around it stay within 4 µm. So the numbers of the table and these indexes fit
  together.
- The text says nothing about the numerical aperture of this table (0.4 to 0.9 for all). The printed
  diameter of the stop gives 0.60.
- Table 2, a lens with four elements, was left out: its radii are rounded to 0.01 mm, and the image
  falls at 1.30 mm instead of the printed 1.495 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
