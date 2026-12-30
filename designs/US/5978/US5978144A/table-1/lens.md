# Monocular, 7.7 times, 21 mm, prior art

- lens: US5978144A/table-1
- source: US5978144A
- example: Table I in text.md
- type: telescope, monocular
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Hong Kong Productivity Council from the patent "Prism for optical system". It has 5
elements and shows the scene 7.7 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 21 mm for drawings.
- Half field: 3.5 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.291 | 4.4 | 1.5163 / 64.1 | element 1 |
| 2 | -35.123 | 2.1 | 1.6199 / 36.3 | element 2 |
| 3 | -153.46 | 28.833 | air |  |
| 4 | infinity | 8 | air |  |
| 5 | infinity | 19.99 | 1.5163 / 64.1 | plate or prism, drawn straight |
| 6 | infinity | 0.5 | air |  |
| 7 | infinity | 35.72 | 1.5163 / 64.1 | plate or prism, drawn straight |
| 8 | infinity | 9.296 | air |  |
| 9 | 123.59 | 1.3 | 1.80608 / 25.4 | element 3 |
| 10 | 10.304 | 6.1 | 1.5891 / 61.2 | element 4 |
| 11 | -14.356 | 0.45 | air |  |
| 12 | 13.614 | 3.9 | 1.6568 / 51.1 | element 5 |
| 13 | -35.617 | 11.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 7.7 |  | 0.05 | printed | Example x in text.md |
| fob | focal length of the objective | surfaces 1 to 3 | 82 | mm | 0.33 | printed | second list of table I in text.md |
| foc | focal length of the ocular | surfaces 9 to 13 | 10.6 | mm | 0.06 | printed | second list of table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 7.728; the light reaches the eye with -2.15
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The text prints d_12 = 0.5. It is 3.9: only then do the thicknesses and the eye distance add up to
  the printed 131.889, and the focal length of the ocular is 10.59, printed 10.6. With 0.5 the lens
  would have no edge.
- The table prints two lists of data: a magnification of 7.9 with 82.7 and 10.2, and 7.7 with 82.0
  and 10.6. The surfaces belong to the second list. The calculated magnification at the eye is 7.73.
- The erecting prisms are drawn straight.
- The light leaves with a convergence of about 2 dioptres; the user moves the ocular a little.
- The table was read by an AI from the text of the patent and traced before it was taken.
