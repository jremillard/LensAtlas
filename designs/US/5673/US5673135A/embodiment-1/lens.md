# Scanning copier for flat panels, 1:1, NA 0.12, lenses and a mirror, embodiment 1

- lens: US5673135A/embodiment-1
- source: US5673135A
- example: Embodiment 1, in text.md
- type: lithography, mirrors and lenses
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.12
- wavelength_um: 0.4358
- reading: AI

## Description

A system for making flat displays, by Topcon. It copies an arc of the mask at its own size onto a
glass plate with the g line of mercury (436 nm), and mask and plate move together under it. The
light passes three lenses, turns back at a concave mirror, and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at the g line (435.8 nm).

## System

- Object at a distance of 599.998 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.12.
- Field: object heights up to 234.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -4013.12 | 90 | 1.526214 |  |
| 2 | sphere | -655.92 | 700 | air |  |
| 3 | sphere | -14455.47 | 70 | 1.729443 |  |
| 4 | sphere | -1406.74 | 100 | air |  |
| 5 | sphere | -895.39 | 40 | 1.599644 |  |
| 6 | sphere | -3079.84 | 380 | air |  |
| 7 | sphere | -2365.56 | -380 | mirror | concave mirror, stop |
| 8 | sphere | -3079.84 | -40 | 1.599644 | way back |
| 9 | sphere | -895.39 | -100 | air |  |
| 10 | sphere | -1406.74 | -70 | 1.729443 | way back |
| 11 | sphere | -14455.47 | -700 | air |  |
| 12 | sphere | -655.92 | -90 | 1.526214 | way back |
| 13 | sphere | -4013.12 | -599.998 | air |  |
| 14 | sphere | infinity |  |  | image |

The number in the material column is the index at 435.8 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |
| f | focal length | the whole way, there and back | -5043 | mm | 20.2 | printed | text |
| f1 | focal length of lens 1 (surfaces 1 and 2) alone |  | 1476 | mm | 11.8 | printed | text |
| f2 | focal length of lens 2 (surfaces 3 and 4) alone |  | 2132 | mm | 17.1 | printed | text |
| f3 | focal length of lens 3 (surfaces 5 and 6) alone |  | -2120 | mm | 17 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Object distance: not printed. It was calculated so that object and image lie at the same distance
  in front of the first lens, 220 mm from the axis, and are sharp there.
- Straight drawing: two flat mirrors turn the light on its way in and out. They are not in the
  table.
- Only an arc 220 mm from the axis is used.
- Rays from a point 220 mm from the axis meet within 1.1 micrometers there. So the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
