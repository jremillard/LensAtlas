# US7054069B1: projector zoom with room for a prism, 22.8 mm, F/2.35, table 1

- lens: US7054069B1/table-1
- source: US7054069B1
- example: Table 1, in text.md
- type: projection lens, zoom
- elements: 16
- surfaces: sphere
- materials: glass names
- configurations: 1
- object: finite
- f_number: 2.35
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

- Object at a distance of 868 from surface 1.
- Stop: surface 19.
- Aperture: 18.67 mm diameter at the stop.
- Field: object heights up to 449.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.9292 | 17 | N-SK2 | surface 11f in the patent |
| 2 | 261.7451 | 1 | air | surface 11b in the patent |
| 3 | 87.19324 | 12 | N-BAK2 | surface 12f in the patent |
| 4 | 38.92731 | 13.13521 | air | surface 12b in the patent |
| 5 | 463.1857 | 7 | N-LLF1 | surface 13f in the patent |
| 6 | 44.84629 | 10.88126 | air | surface 13b in the patent |
| 7 | -88.05297 | 8 | N-FK5 | surface 14f in the patent |
| 8 | 61.84627 | 15.91991 | air | surface 14b in the patent |
| 9 | -67.84419 | 8 | N-FK5 | surface 15f in the patent |
| 10 | -45.98717 | 40.64358 | air | surface 15b in the patent |
| 11 | infinity | 7 | N-F2 | surface 21f in the patent |
| 12 | -170.0234 | 1 | air | surface 21b in the patent |
| 13 | 97.55913 | 6 | SF6 | surface 22f in the patent |
| 14 | 403.0285 | 39.19208 | air | surface 22b in the patent |
| 15 | -150.5413 | 5.32 | N-FK5 | surface 26f in the patent |
| 16 | -25.18061 | 3 | N-SSK8 | surface 27f in the patent |
| 17 | -47.42728 | 0.3 | air | surface 27b in the patent |
| 18 | 45.29572 | 3 | N-FK5 | surface 28f in the patent |
| 19 | -116.2633 | 1 | air | surface 28b in the patent, stop |
| 20 | 151.433 | 3 | N-F2 | surface 41f in the patent |
| 21 | 30.75229 | 10.86639 | air | surface 41b in the patent |
| 22 | -19.33477 | 4.13 | SF6 | surface 42f in the patent |
| 23 | 76.59732 | 8.2 | N-FK5 | surface 43f in the patent |
| 24 | -28.92318 | 0.3 | air | surface 43b in the patent |
| 25 | 251.3355 | 8 | K7 | surface 44f in the patent |
| 26 | -37.01035 | 1.13545 | air | surface 44b in the patent |
| 27 | infinity | 5 | SF10 | surface 45f in the patent |
| 28 | -133.7586 | 1 | air | surface 45b in the patent |
| 29 | 257.5895 | 5 | SF14 | surface 55f in the patent |
| 30 | -92.83876 | 44.193 | air | surface 55b in the patent |

Index at 546.1 nm, from the catalogs of the makers: K7 1.51314, N-BAK2 1.54211, N-F2 1.62408, N-FK5
1.48914, N-LLF1 1.55098, N-SK2 1.60993, N-SSK8 1.62067, SF10 1.73430, SF14 1.76858, SF6 1.81264.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.8 | mm | 0.15 | printed | Table 2 |
| magnification | magnification |  | -0.0234 |  | 0.0002 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a magnification of about -0.0234. The distance of the screen, 868 mm, follows
  from it. The lens works from 800 to 10000 mm.
- The zoom lens is given for one position only, the wide one. The patent does not print the changing
  distances for the others (zoom ratio about 1.2).
- The patent does not print the last distance in the table. The one here is 0.25 mm in front of the
  paraxial focus, where the light is sharpest (about 0.01 mm).
- The text prints a back focal length of 54.0 mm, but the table gives 44 mm in air. The difference
  is what a glass prism of about 30 mm between lens and picture adds. The patent draws such a prism
  but does not give its size, so it is left out here.
- Index matching cement joins two lenses twice (surfaces 26b and 27f, 42b and 43f).
- Field: the picture of 21 mm diameter in front of the lens, printed in the text, divided by the
  magnification.
- N-LLF1 is an old Schott glass; the index of LLF1 is taken for it.
- The printed stop radius (9.335 mm) gives an entrance pupil of 9.93 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
