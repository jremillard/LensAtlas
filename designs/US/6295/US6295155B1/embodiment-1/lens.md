# Endoscope objective, 4 elements, 1.603 mm, f/4.4265

- lens: US6295155B1/embodiment-1
- source: US6295155B1
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, xy polynomial
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.603
- f_number: 4.4265
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed-focus endoscope objective by Olympus with two rotating cubic phase plates beside the stop,
from the patent on frequency converting devices. The plates blur the picture by the same amount over
a long range of distances, and a computer makes it sharp again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The two phase plates lie symmetrically about the stop. State (a) of the patent is given: the depth
  of focus grows. In state (b) the second plate is turned by 180 degrees about the axis, its terms
  are then -0.04 and the two plates cancel each other.
- XY terms: the sag is z = sum of C x^i y^j, with x and y in mm from the axis.

## System

- Object at a distance of 13.5 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.883 / 40.76 | element 1 |
| 2 | 1.009 | 0.75 | air |  |
| 3 | 5.908 | 2.12 | 1.7725 / 49.6 | element 2 |
| 4 | -2 | 0 | air |  |
| 5 | infinity | 0.2 | 1.51633 / 64.14 | plate |
| 6 | infinity | 0.03 | air | phase plate |
| 7 | infinity | 0.03 | air | stop |
| 8 | infinity | 0.2 | 1.51633 / 64.14 | plate, phase plate |
| 9 | infinity | 0.61 | air |  |
| 10 | infinity | 0.62 | 1.514 / 75 | plate |
| 11 | infinity | 0.16 | air |  |
| 12 | 5.772 | 1.3 | 1.6968 / 55.53 | element 3 |
| 13 | -1.444 | 0.28 | 1.84666 / 23.78 | element 4 |
| 14 | -5.02 | 0.1 | air |  |
| 15 | infinity | 0.4 | 1.52287 / 59.9 | plate |
| 16 | infinity | 0.83 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.14 | plate |
| 18 | infinity | 1.25 | 1.52287 / 59.9 | plate |
| 19 | infinity | 0.002201584 | air | to the image |

Materials are index / Abbe number.

| term | surface 6 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^3 y^0 | -0.04 | 0.04 |
| x^0 y^3 | -0.04 | 0.04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.603 | mm | 0.00641 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is at 13.5 mm, the middle one of the three distances of the patent (7, 13.5 and 25 mm).
- The stop is a square of 0.9 mm along x and y.
- The focal length 1.603 and F-number 4.4265 stand in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
