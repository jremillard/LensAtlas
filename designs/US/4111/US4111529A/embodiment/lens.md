# Endoscope objective, 4 elements, 2.5 mm, f/3

- lens: US4111529A/embodiment
- source: US4111529A
- example: Data of FIG. 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus. It is mounted a little to the side of the center of the fiber
bundle, so that the picture shows the spot where the forceps work.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.245 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.51633/64.1 |  |
| 2 | 2.175 | 6.49 | air |  |
| 3 | -49.125 | 1 | 1.6968/55.7 |  |
| 4 | -6.007 | 0.2 | air |  |
| 5 | 7.42 | 1.6 | 1.62041/60.3 |  |
| 6 | -3.187 | 0.5 | 1.84666/23.9 |  |
| 7 | -6.888 | 6.196655 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.08 | printed | Data of FIG. 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: it lies in the space between the first and the second lens. The text does not print where,
  so the middle of the space is taken.
- The table gives a focal length of 2.57 mm; the patent prints 2.5. The light on the axis comes
  together sharply, so the table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
