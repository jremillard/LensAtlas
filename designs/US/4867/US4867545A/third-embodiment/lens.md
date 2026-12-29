# Telecentric lens for magnifications around 1, NA 0.08, third embodiment

- lens: US4867545A/third-embodiment
- source: US4867545A
- example: Third embodiment, Tables 5 and 6, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1
- numerical_aperture: 0.08
- object_field_mm: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying or measuring flat things at about their own size, by Dainippon Screen. It is
telecentric on both sides, so the size of the picture hardly changes when the object is a little too
near or too far. The magnification can be set from 0.58 to 1.73.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.08.
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d7 | d10 | magnification |
|---|---|---|---|---|---|
| 1 | 37.5 | 13 | 148 | 85.25 | -1.73 |
| 2 | 43.87 | 98 | 98 | 43.87 | -1 |
| 3 | 85.25 | 148 | 13 | 37.5 | -0.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1180 | 4 | 1.728/28.3 |  |
| 2 | 38 | 20 | 1.670/47.1 |  |
| 3 | -64 | d3 | air |  |
| 4 | 115 | 2 | 1.607/40.4 |  |
| 5 | 37.8 | 10 | 1.569/56.0 |  |
| 6 | -37.8 | 2 | 1.607/40.4 |  |
| 7 | -115 | d7 | air |  |
| 8 | 64 | 20 | 1.670/47.1 |  |
| 9 | -38 | 4 | 1.728/28.3 |  |
| 10 | -1180 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1.73 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 85.25 | mm | 0.5 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 43.87 | mm | 0.5 | printed | table |
| magnification_3 | magnification | position 3 | -0.58 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 37.5 | mm | 0.5 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the index 1.607 for the lens at surface 8. The third group is the
  first group turned round, so it is 1.670 (Abbe number 47.1). With this the focal length of the
  group is 103.5 as printed (103.56), and the picture lies at the printed distance.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
