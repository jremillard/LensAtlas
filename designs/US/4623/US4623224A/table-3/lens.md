# Eyepiece with a negative field lens, 2 elements, 0.979 mm, f/8

- lens: US4623224A/table-3
- source: US4623224A
- example: Table 3 (the third table of the description)
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.979
- f_number: 8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a flat field, by an inventor without a company named. One very thick lens does the
work of the negative lens and the first positive lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent prints no unit. It is called mm here.
- The patent lists the lens from the objective to the eye. It is turned round here, so that the
  light starts at the eye: the order is reversed and all radii have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.4 | air | stop |
| 2 | 8.088 | 2 | 1.67 / 47.1 | element 1 |
| 3 | -2.695 | 15 | air |  |
| 4 | 3.954 | 6 | 1.67 / 47.1 | element 2 |
| 5 | 1.273 | -2.495666 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.979 | mm | 0.005 | printed | text after the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the exit pupil at the eye, with its printed distance from the last lens.
- Seen from outside, the focus lies inside the thick lens. The last thickness is therefore negative.
- The second table of the patent (focal length 0.741) is left out: its first radii are printed 1560
  and -4025, without a decimal point, and the focal length comes out 1.2 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
