# Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 8

- lens: US6157497A/embodiment-8
- source: US6157497A
- example: Table 9, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.1
- wavelength_um: 0.436
- reading: AI

## Description

One half of a system that copies the mask at its own size on large glass plates, with the g line of
mercury (436 nm), by Nikon, from the patent "Exposure apparatus". The light passes a group of
lenses, turns back at a concave mirror and passes the lenses again. Two such halves follow each
other in the machine.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 436 nm, the wavelength of the lens.

## System

- Object at a distance of 2.43 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -8.43 | 0.39 | 1.48088 |  |
| 2 | sphere | -4.68 | 0.04 | air |  |
| 3 | sphere | -27.09 | 0.54 | 1.48088 |  |
| 4 | sphere | -2.63 | 0.35 | 1.60384 |  |
| 5 | sphere | -7.41 | 0.04 | air |  |
| 6 | sphere | 5.15 | 0.43 | 1.48088 |  |
| 7 | sphere | -33.16 | 4.63 | air |  |
| 8 | sphere | 9.38 | 0.33 | 1.48088 |  |
| 9 | sphere | 5.77 | 0.65 | air |  |
| 10 | sphere | -9.88 | -0.65 | mirror | concave mirror, stop |
| 11 | sphere | 5.77 | -0.33 | 1.48088 | way back |
| 12 | sphere | 9.38 | -4.63 | air | way back |
| 13 | sphere | -33.16 | -0.43 | 1.48088 | way back |
| 14 | sphere | 5.15 | -0.04 | air | way back |
| 15 | sphere | -7.41 | -0.35 | 1.60384 | way back |
| 16 | sphere | -2.63 | -0.54 | 1.48088 | way back |
| 17 | sphere | -27.09 | -0.04 | air | way back |
| 18 | sphere | -4.68 | -0.39 | 1.48088 | way back |
| 19 | sphere | -8.43 | -2.459194 | air | way back |
| 20 | sphere | infinity |  |  | image |

The number in the material column is the index at 436 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Image distance: with the rounded numbers of the table it is 2.459, and the object distance is
  2.43.
- Scale: the patent prints the table for an image height of 1.
- Last thickness: not printed. It is the paraxial image distance of the table.
- With NA 0.1 the path difference on the axis is 0.0012 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
