# Relay of three mirrors for an eye inspection device, 1x

- lens: US12513380B2/example-3
- source: US12513380B2
- example: Third numerical example, in text.md
- type: relay lens, mirrors
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A relay of two concave mirrors and a small convex mirror between them (the form of Offner) by Canon,
which carries the picture made by both eyes of a person to one image sensor, from the patent
"Optical system and inspection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The system has only mirrors.

## System

- Object at a distance of 200 from surface 1.
- Stop: surface 2.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -200 | -100 | mirror |  |
| 2 | sphere | -100 | 100 | mirror | aperture stop |
| 3 | sphere | -200 | -200 | mirror |  |
| 4 | sphere | infinity |  |  | image |

No glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.001 | printed | Table 1 |
| bf | paraxial image distance from the last mirror |  | -200 | mm | 0.01 | printed | third example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts distances against the light (-200, 100, -100, 200); here the light starts in the
  positive direction, so all distances have the other sign. The radii are as printed, all three
  centers of curvature lie in the object plane.
- The light runs beside the axis; no field is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
