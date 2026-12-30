# Exposure system for 1:1 copies, Dyson type, NA 0.1, embodiment 1

- lens: US6157497A/embodiment-1
- source: US6157497A
- example: Table 1, in text.md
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

- Object at a distance of 2.33 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -11.87 | 0.38 | 1.60384 |  |
| 2 | sphere | -5.42 | 0.05 | air |  |
| 3 | sphere | -85.84 | 0.55 | 1.50332 |  |
| 4 | sphere | -3 | 0.08 | air |  |
| 5 | sphere | -2.94 | 0.33 | 1.60384 |  |
| 6 | sphere | -18.79 | 0.05 | air |  |
| 7 | sphere | 6.8 | 0.44 | 1.50332 |  |
| 8 | sphere | -10.44 | 3.77 | air |  |
| 9 | sphere | 7.63 | 0.33 | 1.52670 |  |
| 10 | sphere | 5.47 | 1.35 | air |  |
| 11 | sphere | -9.94 | -1.35 | mirror | concave mirror, stop |
| 12 | sphere | 5.47 | -0.33 | 1.52670 | way back |
| 13 | sphere | 7.63 | -3.77 | air | way back |
| 14 | sphere | -10.44 | -0.44 | 1.50332 | way back |
| 15 | sphere | 6.8 | -0.05 | air | way back |
| 16 | sphere | -18.79 | -0.33 | 1.60384 | way back |
| 17 | sphere | -2.94 | -0.08 | air | way back |
| 18 | sphere | -3 | -0.55 | 1.50332 | way back |
| 19 | sphere | -85.84 | -0.05 | air | way back |
| 20 | sphere | -5.42 | -0.38 | 1.60384 | way back |
| 21 | sphere | -11.87 | -2.337205 | air | way back |
| 22 | sphere | infinity |  |  | image |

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
- Image distance: with the rounded numbers of the table it is 2.337, and the object distance is
  2.33.
- Scale: the patent prints the table for an image height of 1.
- Last thickness: not printed. It is the paraxial image distance of the table.
- With NA 0.1 the path difference on the axis is 0.00017 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
