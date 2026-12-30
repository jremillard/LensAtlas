# Copying lens, 3 elements, 100 mm, f/8.5

- lens: US5155632A/example-2
- source: US5155632A
- example: Example 2 in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8.5
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Copying lens system". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/8.5, with a half field of 22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.839 | 4.529 | 1.56883 / 56.3 | element 1 |
| 2 | 24.516 | 1.671 | air |  |
| 3 | -25.607 | 0.757 | 1.58144 / 40.8 | element 2 |
| 4 | 26.375 | 1.234 | air |  |
| 5 | 50.742 | 1.991 | 1.6935 / 53.2 | element 3 |
| 6 | -24.956 | 94.9606 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 2 is printed as 42.516 and taken as 24.516. As printed
  the focal length is 55.3 mm. A search for one wrong digit in all numbers of the table gives only
  this one, and then the focal length is 100.01 mm. The printed ratios of table 5, 0.97 for the
  radii 3 and 4 and 2.03 for the radii 5 and 6, hold, so those radii are right.
- Aperture and field: the text says that the examples have an F-number of about 8.5 and cover half
  angles up to about 22 degrees.
- The text says that the lens is used for magnifications from 0.5 to 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
