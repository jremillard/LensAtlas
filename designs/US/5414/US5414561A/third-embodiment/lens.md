# Telecentric lens for magnifications 0.8 to 1.25, third embodiment

- lens: US5414561A/third-embodiment
- source: US5414561A
- example: Third embodiment, Tables 6 and 7, in text.md
- type: copying lens
- elements: 8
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
the middle group, and object and image, changes the magnification. Here object, image and the outer
groups stay in place, and the middle group splits into two halves.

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

| position | object distance | d3 | d6 | d9 | d12 | magnification |
|---|---|---|---|---|---|---|
| 1 | 146.42 | 68.594 | 5.937 | 113.029 | 146.42 | -0.8 |
| 2 | 146.42 | 93.28 | 1 | 93.28 | 146.42 | -1 |
| 3 | 146.42 | 113.029 | 5.937 | 68.594 | 146.42 | -1.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.11 | 3.2 | 1.75692/31.7 |  |
| 2 | 32.75 | 8 | 1.69350/50.8 |  |
| 3 | -117.5 | d3 | air |  |
| 4 | -73.05 | 1.6 | 1.52944/51.7 |  |
| 5 | 33.4 | 3.5 | 1.60717/40.4 |  |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 3.5 | 1.60717/40.4 |  |
| 8 | -33.4 | 1.6 | 1.52944/51.7 |  |
| 9 | 73.05 | d9 | air |  |
| 10 | 117.5 | 8 | 1.69350/50.8 |  |
| 11 | -32.75 | 3.2 | 1.75692/31.7 |  |
| 12 | -122.11 | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.8 |  | 0.01 | printed | table |
| magnification_2 | magnification | position 2 | -1 |  | 0.01 | printed | table |
| magnification_3 | magnification | position 3 | -1.25 |  | 0.01 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object and image distance; they are half of what is left of the
  printed object to image distance (513).
- F-numbers printed for the positions, on the image side: 8, 10, 12.5. Largest object heights: 4, 4,
  3.2.
- Stop: not marked. In a telecentric lens of three groups it lies in the middle group.
- The table was read by an AI from the text of the patent and traced before it was taken.
