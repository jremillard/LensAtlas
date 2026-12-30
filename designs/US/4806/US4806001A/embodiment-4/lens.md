# Endoscope objective, 6 elements, 1 mm, f/3.045

- lens: US4806001A/embodiment-4
- source: US4806001A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.045
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.045, with a half field
of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3197 | 0.2583 | 1.883 / 40.78 | element 1 |
| 2 | 0.6814 | 0.8784 | air |  |
| 3 | 1.8634 | 0.4254 | 1.741 / 52.68 | element 2 |
| 4 | 129.9784 | 0.2067 | air |  |
| 5 | -61.4126 | 0.4274 | 1.741 / 52.68 | element 3 |
| 6 | -1.6314 | 0.0572 | air |  |
| 7 | infinity | 0.0572 | air | stop |
| 8 | 3.9424 | 0.6651 | 1.51633 / 64.15 | element 4 |
| 9 | -0.5959 | 0.2287 | 1.80518 / 25.43 | element 5 |
| 10 | -1.1681 | 0.0517 | air |  |
| 11 | infinity | 0.2859 | 1.53172 / 48.9 |  |
| 12 | infinity | 0.4031 | air |  |
| 13 | -3.1629 | 0.2287 | 1.72825 / 28.46 | element 6 |
| 14 | 62.5974 | 0.5718 | air |  |
| 15 | infinity | 0.2859 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.1132475 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 0.9126 for the height of the image at 50 degrees. The calculated height is
  0.8576 for an object at infinity and 0.9048 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
