# Eyepiece with a negative field lens, 3 elements, 1.03 mm, f/5

- lens: US4623224A/table-1
- source: US4623224A
- example: Table 1 (the first table of the description)
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.03
- f_number: 5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a flat field, by an inventor without a company named. A negative lens in front of
the focus and two widely spaced positive lenses cancel the curvature of field and the color errors.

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
| 1 | infinity | 0.948 | air | stop |
| 2 | 2 | 0.5 | 1.517 / 64.5 | element 1 |
| 3 | -2 | 2.24 | air |  |
| 4 | 2 | 0.5 | 1.649 / 33.8 | element 2 |
| 5 | -2 | 1.1 | air |  |
| 6 | -0.6667 | 0.3 | 1.517 / 64.5 | element 3 |
| 7 | 4 | -0.882383 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03 | mm | 0.005 | printed | text after the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the exit pupil at the eye, with its printed distance from the last lens.
- The focus lies inside the eyepiece: the negative lens meets the light of the objective before it
  comes to a point. The last thickness is therefore negative.
- The second table of the patent (focal length 0.741) is left out: its first radii are printed 1560
  and -4025, without a decimal point, and the focal length comes out 1.2 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
