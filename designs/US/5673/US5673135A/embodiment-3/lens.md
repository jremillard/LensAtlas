# Scanning copier for flat panels, 1:1, NA 0.12, lenses and a mirror, embodiment 3

- lens: US5673135A/embodiment-3
- source: US5673135A
- example: Embodiment 3, in text.md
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

- Object at a distance of 535.241 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.12.
- Field: object heights up to 228.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -2949.42 | 95 | 1.526814 |  |
| 2 | sphere | -588.29 | 608 | air |  |
| 3 | sphere | -4822.14 | 70 | 1.526814 |  |
| 4 | sphere | -1471.79 | 251 | air |  |
| 5 | sphere | -744.07 | 62 | 1.599644 |  |
| 6 | sphere | -1173.27 | 267 | air |  |
| 7 | sphere | -2099.11 | -267 | mirror | concave mirror, stop |
| 8 | sphere | -1173.27 | -62 | 1.599644 | way back |
| 9 | sphere | -744.07 | -251 | air |  |
| 10 | sphere | -1471.79 | -70 | 1.526814 | way back |
| 11 | sphere | -4822.14 | -608 | air |  |
| 12 | sphere | -588.29 | -95 | 1.526814 | way back |
| 13 | sphere | -2949.42 | -535.241 | air |  |
| 14 | sphere | infinity |  |  | image |

The number in the material column is the index at 435.8 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |
| f | focal length | the whole way, there and back | -6274 | mm | 25.1 | printed | text |
| f1 | focal length of lens 1 (surfaces 1 and 2) alone |  | 1376 | mm | 11 | printed | text |
| f2 | focal length of lens 2 (surfaces 3 and 4) alone |  | 3992 | mm | 31.9 | printed | text |
| f3 | focal length of lens 3 (surfaces 5 and 6) alone |  | -3586 | mm | 28.7 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Object distance: not printed. It was calculated so that object and image lie at the same distance
  in front of the first lens, 220 mm from the axis, and are sharp there.
- Straight drawing: two flat mirrors turn the light on its way in and out. They are not in the
  table.
- Only an arc 220 mm from the axis is used.
- Indexes: the patent prints 1.526214 for the first two lenses and 1.534790 for the third. With
  these the third lens has a focal length of -4005 mm (printed: -3586), the first two 1377 and 3997
  (printed: 1376 and 3992), and the picture is blurred by 40 micrometers. With 1.599644, the value
  of embodiment 1 for the same Abbe number 40.5, and 1.526814 all printed focal lengths follow and
  the blur is 3 micrometers.
- Rays from a point 220 mm from the axis meet within 3.0 micrometers there. So the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
