# Telecentric lens for magnifications around 1, NA 0.068, first embodiment

- lens: US4867545A/first-embodiment
- source: US4867545A
- example: First embodiment, Tables 1 and 2, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1
- numerical_aperture: 0.068
- object_field_mm: 9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying or measuring flat things at about their own size, by Dainippon Screen. It is
telecentric on both sides, so the size of the picture hardly changes when the object is a little too
near or too far. The middle group moves to change the magnification by 10 %.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.068.
- Field: image heights up to 4.5.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d7 | d10 | magnification |
|---|---|---|---|---|---|
| 1 | 51.16 | 73.8 | 93.8 | 51.49 | -1.11 |
| 2 | 51.16 | 83.8 | 83.8 | 51.16 | -1 |
| 3 | 51.16 | 93.8 | 73.8 | 51.43 | -0.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.4 | 16 | 1.564/60.8 |  |
| 2 | -24.8 | 3.2 | 1.744/45.1 |  |
| 3 | -232 | d3 | air |  |
| 4 | 92.8 | 1.6 | 1.670/47.1 |  |
| 5 | 24.8 | 8 | 1.623/58.2 |  |
| 6 | -24.8 | 1.6 | 1.670/47.1 |  |
| 7 | -92.8 | d7 | air |  |
| 8 | 232 | 3.2 | 1.744/45.1 |  |
| 9 | 24.8 | 16 | 1.564/60.8 |  |
| 10 | -42.4 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1.11 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 51.49 | mm | 0.5 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 51.16 | mm | 0.5 | printed | table |
| magnification_3 | magnification | position 3 | -0.9 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 51.43 | mm | 0.5 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
