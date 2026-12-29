# Microscope condenser, 4 elements, 13.6 mm

- lens: US5657166A/embodiment-2
- source: US5657166A
- example: Embodiment 2
- type: microscope condenser
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope condenser by Nikon Corporation from the patent "Condenser lens system for use in a
microscope". It has 4 elements with spherical surfaces only. The focal length is 13.6 mm. It is an
immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 27.2.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.31 | 8.3 | 1.59319 / 67.9 | element 1 |
| 2 | -26.23 | 1 | 1.86074 / 23 | element 2 |
| 3 | -141 | 0.1 | air |  |
| 4 | 19.3 | 4.7 | 1.77279 / 49.5 | element 3 |
| 5 | 50.5 | 3 | air |  |
| 6 | 8.32 | 11.5 | 1.45847 / 67.7 | element 4 |
| 7 | infinity | 1.85 | 1.33306 / 54 | water, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.6 | mm | 0.0544 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.85 | mm | 0.0074 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of 1.0.
- Stop: the drawing shows a stop in front of the condenser, but the patent does not print its
  distance.
