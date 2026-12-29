# Microscope condenser, 5 elements, 15 mm

- lens: US5699197A/embodiment-4
- source: US5699197A
- example: Embodiment 4
- type: microscope condenser
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope condenser by Nikon Corporation from the patent "Microscope with a condenser lens system
having a tapered portion". It has 5 elements with spherical surfaces only. The focal length is 15
mm. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 27.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 2 | 1.80458 / 25.5 | element 1 |
| 2 | 19.4 | 9.2 | 1.56883 / 56.1 | element 2 |
| 3 | -163.7 | 0.2 | air |  |
| 4 | 61.5 | 4 | 1.78797 / 47.5 | element 3 |
| 5 | -245 | 0.2 | air |  |
| 6 | 26.55 | 5 | 1.78797 / 47.5 | element 4 |
| 7 | 75.3 | 0.2 | air |  |
| 8 | 16.85 | 10 | 1.67025 / 57.5 | element 5 |
| 9 | infinity | 3 | 1.45847 / 67.7 |  |
| 10 | infinity | 9 | 1.33306 / 54 | water, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9 | mm | 0.036 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of 0.9.
- Stop: the drawing shows a stop in front of the condenser, but the patent does not print its
  distance.
