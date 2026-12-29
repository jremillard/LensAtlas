# Relay lens at magnification 1 for a projector with three liquid crystal panels

- lens: US5597222A/table-1
- source: US5597222A
- example: Table 1, FIG. 3, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1
- object_field_mm: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that copies the picture of a liquid crystal panel at its own size, by IBM. It is telecentric
on both sides and leaves room for a 55 mm glass cube in front and behind, where the red, green and
blue pictures are joined. A normal projection lens then throws the copy on the screen. The second
half is the first half turned round.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.1.
- Field: object heights up to 25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 55 | 1.517/64.2 | BK7 |
| 2 | infinity | 32.2803 | air |  |
| 3 | 119.0363 | 20 | 1.713/53.8 | LAK8 |
| 4 | -86.9036 | 7.1797 | air |  |
| 5 | -58.2382 | 10 | 1.648/33.8 | SF2 |
| 6 | 89.418 | 33.14 | air |  |
| 7 | -663.4999 | 23.5 | 1.713/53.8 | LAK8 |
| 8 | -66.8152 | 1 | air |  |
| 9 | 85.3654 | 15 | 1.713/53.8 | LAK8 |
| 10 | 162.9981 | 19.4 | air |  |
| 11 | -106.1404 | 7 | 1.689/31.2 | SF8 |
| 12 | 848.8993 | 70 | air |  |
| 13 | infinity | 70 | air | stop |
| 14 | -848.8993 | 7 | 1.689/31.2 | SF8 |
| 15 | 106.1404 | 19.4 | air |  |
| 16 | -162.9981 | 15 | 1.713/53.8 | LAK8 |
| 17 | -85.3654 | 1 | air |  |
| 18 | 66.8152 | 23.5 | 1.713/53.8 | LAK8 |
| 19 | 663.4999 | 33.14 | air |  |
| 20 | -89.418 | 10 | 1.648/33.8 | SF2 |
| 21 | 58.2382 | 7.1797 | air |  |
| 22 | 86.9036 | 20 | 1.713/53.8 | LAK8 |
| 23 | -119.0363 | 32.2803 | air |  |
| 24 | infinity | 55 | 1.517/64.2 | BK7 |
| 25 | infinity | 30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text |
| image | distance from the last surface to the paraxial image |  | 30 | mm | 0.3 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is calculated from the printed half opening of the stop, 13.9 mm. The other
  half openings are in text.md.
- The radius .0000 of the table means a plane.
- Surfaces 1, 2, 24 and 25 are the two glass cubes.
- The table was read by an AI from the text of the patent and traced before it was taken.
