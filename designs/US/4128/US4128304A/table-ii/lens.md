# Abbe microscope condenser of two cemented pairs, 10.5 mm

- lens: US4128304A/table-ii
- source: US4128304A
- example: Table II, in text.md
- type: microscope condenser
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope condenser that keeps the simple form of the Abbe condenser, but with two cemented pairs
in place of two single lenses. By American Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 18.9.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.74 | air | aperture stop, front pupil |
| 2 | 20.5357 | 10.145 | 1.6203 / 60.3 |  |
| 3 | -13.2638 | 2 | 1.786 / 25.5 |  |
| 4 | -45.7739 | 0.1 | air |  |
| 5 | 8.5021 | 8.053 | 1.66741 / 41.9 |  |
| 6 | infinity | 4.095 | 1.786 / 25.5 |  |
| 7 | infinity | 0.3 | air |  |
| 8 | infinity | 1.25 | 1.5244 / 58.3 | slide |
| 9 | infinity | 0.0003443078 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.03 | printed | Table II and text (X) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light comes from the lamp side and is focused on the object on the slide. The first surface is
  the front pupil, where the aperture diaphragm of the microscope stands.
- The numerical aperture is printed as "approximately 0.90".
- The pupil diameter is twice the focal length times 0.90.
- The table was read by an AI from the text of the patent and traced before it was taken.
