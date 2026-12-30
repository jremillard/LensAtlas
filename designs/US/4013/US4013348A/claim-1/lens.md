# Symmetrical lens for color copies with a filter in the middle, 280 mm, f/5

- lens: US4013348A/claim-1
- source: US4013348A
- example: Claim 1 and the table of the description, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 280
- f_number: 5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetrical lens of six elements by Canon for color copying machines, for magnifications from 1 to
1.6. The color filter sits in the middle of the lens, where the light is narrow. So the filters can
be small and are quickly changed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 497.82 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.5292 | 17.97062 | 1.63854/55.4 |  |
| 2 | infinity | 3.783808 | air |  |
| 3 | -1047.838 | 3.094952 | 1.58215/42.1 |  |
| 4 | 49.63476 | 6.988576 | air |  |
| 5 | 90.30532 | 7.288092 | 1.60729/49.3 |  |
| 6 | 158.1714 | 19.46818 | air |  |
| 7 | infinity | 5.990208 | 1.51633/64.1 | color filter |
| 8 | infinity | 14.23674 | air |  |
| 9 | -158.1714 | 7.288092 | 1.60729/49.3 |  |
| 10 | -90.30532 | 6.988576 | air |  |
| 11 | -49.63476 | 3.094952 | 1.58215/42.1 |  |
| 12 | 1047.838 | 3.783808 | air |  |
| 13 | infinity | 17.97062 | 1.63854/55.4 |  |
| 14 | -63.5292 | 497.82 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 280 | mm | 2.8 | printed | claim 1, in text.md |
| magnification | magnification |  | -1 |  | 0.004 | printed | claim 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm in the middle space, beside the filter. Its place is not
  printed.
- The table is given in parts of the focal length. All lengths were multiplied by 280 mm.
- The description and the claims differ twice. The fourth radius is 0.177267 in the description and
  1.77267 in the claim; the fifth thickness is 0.260289 in the description and 0.0260289 in the
  claim. Only 0.177267 with 0.0260289 makes a lens: at magnification 1 the light on the axis then
  comes together within 0.6 wavelengths at the full aperture, and the field is flat to 1 mm out to
  20 degrees.
- The focal length is 282.5 mm in the trace, 0.9 percent more than printed.
- A number d6 is not printed. The space in front of the filter is the printed d7.
- The object distance is calculated for magnification 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
