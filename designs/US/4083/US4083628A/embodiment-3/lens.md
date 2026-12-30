# Symmetrical copying lens, 6 elements, f/8

- lens: US4083628A/embodiment-3
- source: US4083628A
- example: Embodiment 3
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 8
- half_field_deg: not given
- magnification: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens for large originals at about one to one, by Olympus. The rear half is the mirror
image of the front half. It is made to light the corners of the picture as evenly as the center.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at a distance of 1.87647 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1591 | 0.027 | 1.63854 / 55.4 | element 1 |
| 2 | 0.3057 | 0.018 | 1.58144 / 40.7 | element 2 |
| 3 | 0.1309 | 0.0328 | air |  |
| 4 | 0.2247 | 0.0282 | 1.53996 / 59.5 | element 3 |
| 5 | 0.3209 | 0.02125 | air |  |
| 6 | infinity | 0.02125 | air | stop |
| 7 | -0.3209 | 0.0282 | 1.53996 / 59.5 | element 4 |
| 8 | -0.2247 | 0.0328 | air |  |
| 9 | -0.1309 | 0.018 | 1.58144 / 40.7 | element 5 |
| 10 | -0.3057 | 0.027 | 1.63854 / 55.4 | element 6 |
| 11 | -0.1591 | 1.876475 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table of embodiment 3 |
| f_g1 | focal length, cemented pair, surfaces 1 to 3 |  | -8.795 | mm | 0.07036 | printed | table of embodiment 3 |
| f_e3 | focal length, element 3, surfaces 4 to 5 |  | 1.259 | mm | 0.010072 | printed | table of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has the front half only. The text says that the rear half is the same with opposite
  radii, symmetrical to the stop in the middle.
- Object distance: calculated for a magnification of 1 : 1. The patent says "about X1" and prints no
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
