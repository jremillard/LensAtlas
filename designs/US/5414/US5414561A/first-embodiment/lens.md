# Telecentric lens for magnifications 0.5 to 2, first embodiment

- lens: US5414561A/first-embodiment
- source: US5414561A
- example: First embodiment, Tables 2 and 3, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: -1
- numerical_aperture: 0.05
- object_field_mm: 8.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for measuring or copying flat things, by Dainippon Screen. It is telecentric on both sides,
so the size of the picture hardly changes when the object is a little too near or too far. Moving
the middle group, and object and image, changes the magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.05.
- Field: object heights up to 4.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d7 | d10 | magnification |
|---|---|---|---|---|---|
| 1 | 96.387 | 43.313 | 193.393 | 146.503 | -0.5 |
| 2 | 146.506 | 93.28 | 93.28 | 146.506 | -1 |
| 3 | 146.355 | 193.39 | 43.1 | 96.982 | -2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.11 | 3.2 | 1.75692/31.7 |  |
| 2 | 32.75 | 8 | 1.69350/50.8 |  |
| 3 | -117.5 | d3 | air |  |
| 4 | -73.05 | 1.6 | 1.52944/51.7 |  |
| 5 | 33.4 | 8 | 1.60717/40.4 |  |
| 6 | -33.4 | 1.6 | 1.52944/51.7 |  |
| 7 | 73.05 | d7 | air |  |
| 8 | 117.5 | 8 | 1.69350/50.8 |  |
| 9 | -32.75 | 3.2 | 1.75692/31.7 |  |
| 10 | -122.11 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.5 |  | 0.01 | printed | table |
| image_1 | distance from the last surface to the paraxial image | position 1 | 146.503 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 146.506 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -2 |  | 0.01 | printed | table |
| image_3 | distance from the last surface to the paraxial image | position 3 | 96.982 | mm | 0.7 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-numbers printed for the positions, on the image side: 8.333, 10, 20. Largest object heights: 4,
  4, 4.
- The second embodiment (Tables 4 and 5) is the same lens used from 0.9 to 1.1 with a fixed object,
  so it is not listed.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
