# F-theta lens for a laser printer, 5 elements, f/23.06

- lens: US4755030A/embodiment-2
- source: US4755030A
- example: Embodiment 2
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 23.06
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
| 1 | -0.14778 | 0.016187 | 1.63613 | element 1 |
| 2 | -0.11102 | 0.012378 | air |  |
| 3 | -0.10963 | 0.011426 | 1.57216 | element 2 |
| 4 | -0.48942 | 0.034216 | air |  |
| 5 | -0.57131 | 0.0219 | 1.63613 | element 3 |
| 6 | -0.317 | 0.000952 | air |  |
| 7 | -0.77127 | 0.036183 | 1.51509 | element 4 |
| 8 | -0.29422 | 0.000952 | air |  |
| 9 | -1.80914 | 0.033136 | 1.51509 | element 5 |
| 10 | -0.48847 | 1.242551 | air |  |

Materials are indexes at 632.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the scanning mirror stands in front of the lens. The patent does not print its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
