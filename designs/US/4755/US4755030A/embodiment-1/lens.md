# F-theta lens for a laser printer, 5 elements, f/23.7

- lens: US4755030A/embodiment-1
- source: US4755030A
- example: Embodiment 1
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 23.7
- wavelength_um: 0.6328
- reading: AI

## Description

A scan lens for a laser printer or a facsimile machine, by Matsushita. Four thin positive lenses and
one negative lens curve around the scanning mirror. The spot moves at a steady speed when the mirror
turns steadily.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the helium-neon laser, 632.8 nm.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.526.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.14191 | 0.011785 | 1.63613 | element 1 |
| 2 | -0.11008 | 0.014 | air |  |
| 3 | -0.10999 | 0.024934 | 1.56459 | element 2 |
| 4 | -0.69993 | 0.015998 | air |  |
| 5 | -0.65254 | 0.023998 | 1.61985 | element 3 |
| 6 | -0.29656 | 0.001315 | air |  |
| 7 | -0.67047 | 0.03 | 1.46300 | element 4 |
| 8 | -0.29104 | 0.0004 | air |  |
| 9 | -1.65163 | 0.0334 | 1.49668 | element 5 |
| 10 | -0.36443 | 1.238182 | air |  |

Materials are indexes at 632.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the scanning mirror stands in front of the lens. The patent does not print its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
