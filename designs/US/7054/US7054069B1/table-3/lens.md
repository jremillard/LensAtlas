# US7054069B1: projector zoom with room for a prism, 23 mm, F/2.3, table 3

- lens: US7054069B1/table-3
- source: US7054069B1
- example: Table 3, in text.md
- type: projection lens, zoom
- elements: 14
- surfaces: sphere
- materials: glass names
- configurations: 1
- object: finite
- f_number: 2.3
- object_field_mm: 897
- wavelength_um: 0.5461
- reading: AI

## Description

A projector lens that throws the picture of a small display on a near screen. A long space behind
the lens leaves room for the prism that lights the display. Only spherical glass lenses are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), the middle of the light
  in the patent, see below the table.

## System

- Object at a distance of 886 from surface 1.
- Stop: surface 19.
- Aperture: 20.6 mm diameter at the stop.
- Field: object heights up to 449.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 387.565 | 8 | SF4 | surface 211f in the patent |
| 2 | infinity | 1 | air | surface 211b in the patent |
| 3 | 127.008 | 5 | BK7 | surface 212f in the patent |
| 4 | 49.046 | 17 | air | surface 212b in the patent |
| 5 | -245.05 | 5 | BK7 | surface 213f in the patent |
| 6 | 61.215 | 30.362 | air | surface 213b in the patent |
| 7 | -94.94 | 9 | BK7 | surface 214f in the patent |
| 8 | -61.215 | 37.84 | air | surface 214b in the patent |
| 9 | infinity | 5 | SF4 | surface 221f in the patent |
| 10 | 94.94 | 4.6 | air | surface 221b in the patent |
| 11 | infinity | 8 | SF4 | surface 222f in the patent |
| 12 | -94.94 | 1 | air | surface 222b in the patent |
| 13 | 86.94 | 6 | SF4 | surface 223f in the patent |
| 14 | 142.219 | 41.24 | air | surface 223b in the patent |
| 15 | -52.112 | 6 | BK7 | surface 226f in the patent |
| 16 | -42.17 | 1 | air | surface 226b in the patent |
| 17 | 42.17 | 8 | BK7 | surface 227f in the patent |
| 18 | infinity | 2 | air | surface 227b in the patent |
| 19 | infinity | 5.1 | air | surface 230 in the patent, stop |
| 20 | 42.17 | 4 | SF4 | surface 241f in the patent |
| 21 | 24.731 | 8 | air | surface 241b in the patent |
| 22 | -20.332 | 4 | SF4 | surface 242f in the patent |
| 23 | 127.008 | 11 | BK7 | surface 243f in the patent |
| 24 | -29.955 | 1 | air | surface 243b in the patent |
| 25 | infinity | 7.1 | S-LAM59 | surface 244f in the patent |
| 26 | -54.003 | 1 | air | surface 244b in the patent |
| 27 | 98.09 | 7.8 | S-LAM59 | surface 255f in the patent |
| 28 | -98.09 | 44.216 | air | surface 255b in the patent |

Index at 546.1 nm, from the catalogs of the makers: BK7 1.51872, S-LAM59 1.70042, SF4 1.76166.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.6 | printed | text, "about 23 mm" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names screens at 800 to 10000 mm for the first lens and prints no distance for this
  one. The distance of the screen, 886 mm, is taken so that the magnification is that of the first
  lens, -0.0234.
- The zoom lens is given for one position only, the wide one. The patent does not print the changing
  distances for the others (zoom ratio about 1.2).
- The patent does not print the last distance in the table. The one here is 0.25 mm in front of the
  paraxial focus, where the light is sharpest (about 0.01 mm).
- The text prints a back focal length of 54.0 mm, but the table gives 44 mm in air. The difference
  is what a glass prism of about 30 mm between lens and picture adds. The patent draws such a prism
  but does not give its size, so it is left out here.
- Index matching cement joins lenses 242 and 243.
- Field: the picture of 21 mm diameter in front of the lens, printed in the text, divided by the
  magnification.
- The stop (diameter 20.6 mm) gives F/2.26 for a distant screen; the patent prints about 2.3.
- BK7 is entered as N-BK7.
- The table was read by an AI from the text of the patent and traced before it was taken.
