# Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 6

- lens: US6157497A/embodiment-6
- source: US6157497A
- example: Table 7, in text.md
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

- Object at a distance of 2.29 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -12.83 | 0.55 | 1.50332 |  |
| 2 | sphere | -2.24 | 0.38 | 1.60384 |  |
| 3 | sphere | -5.05 | 0.05 | air |  |
| 4 | sphere | 10.57 | 0.55 | 1.50332 |  |
| 5 | sphere | -8.2 | 0.38 | 1.52670 |  |
| 6 | sphere | -12.32 | 4.81 | air |  |
| 7 | sphere | 8.99 | 0.38 | 1.52670 |  |
| 8 | sphere | 7.56 | 2.6 | air |  |
| 9 | sphere | -12.33 | -2.6 | mirror | concave mirror, stop |
| 10 | sphere | 7.56 | -0.38 | 1.52670 | way back |
| 11 | sphere | 8.99 | -4.81 | air | way back |
| 12 | sphere | -12.32 | -0.38 | 1.52670 | way back |
| 13 | sphere | -8.2 | -0.55 | 1.50332 | way back |
| 14 | sphere | 10.57 | -0.05 | air | way back |
| 15 | sphere | -5.05 | -0.38 | 1.60384 | way back |
| 16 | sphere | -2.24 | -0.55 | 1.50332 | way back |
| 17 | sphere | -12.83 | -2.30558 | air | way back |
| 18 | sphere | infinity |  |  | image |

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
- Image distance: with the rounded numbers of the table it is 2.306, and the object distance is
  2.29.
- Scale: the patent prints the table for an image height of 1.
- Last thickness: not printed. It is the paraxial image distance of the table.
- With NA 0.1 the path difference on the axis is 0.00017 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
