# Telecentric retrofocus lens f/4 with room for a thick prism

- lens: US3947094A/table-1
- source: US3947094A
- example: Table 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A lens whose main rays leave parallel to the axis, with a very long distance to the image, so that a
thick prism fits behind it, for example a color-splitting one. By Asahi Kogaku. The lengths are for
a focal length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 11.982 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.58 | 6.7 | 1.76182 / 26.6 |  |
| 2 | -84.77 | 23.2 | air |  |
| 3 | -42.475 | 4.6 | 1.713 / 54 |  |
| 4 | 462 | 27.9 | air |  |
| 5 | -420 | 3.5 | 1.48749 / 70.1 |  |
| 6 | 71.5 | 22.4 | 1.51118 / 51 |  |
| 7 | 1013 | 5.9 | air |  |
| 8 | -210.5 | 11.8 | 1.48749 / 70.1 |  |
| 9 | -53.3 | 0.2 | air |  |
| 10 | 215.9 | 12.4 | 1.43387 / 95.1 |  |
| 11 | -111.84 | 6.4 | air |  |
| 12 | -76.6 | 3.5 | 1.7552 / 27.5 |  |
| 13 | -151.61 | 0.2 | air |  |
| 14 | 122.27 | 13.5 | 1.43387 / 95.1 |  |
| 15 | -187.27 | 8.2 | air |  |
| 16 | infinity | 130 | 1.51633 / 64.1 | prism or plate behind the lens |
| 17 | infinity | 69.67974 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 in text.md |
| bf_without | back focus without the plate, distance behind surface 15 |  | 163.7 | mm | 0.3 | printed | Table 1 in text.md |

## Printed but not compared

- Aberration coefficients of Table 2, and the curves.

## Notes

- Stop: the patent puts it 1 mm (0.01 f) in front of the front focal point. The front focal point
  lies 16.94 mm behind surface 1, seen from the object, so the image of the stop lies at 15.94 mm.
  Between the surfaces 2 and 3 that is 11.982 mm behind surface 2. That makes the main rays leave
  almost parallel to the axis.
- The printed back focus of 163.7 mm leaves out the plate. The focus behind the plate is calculated.
- The angle of field of 21 degrees is taken as the half field. The patent does not say which it is.
- The table was read by an AI from the text of the patent and traced before it was taken.
