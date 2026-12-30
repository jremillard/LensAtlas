# Wide-angle projection lens, 21.3 mm, F/1.54

- lens: US6671102B2/example-1
- source: US6671102B2
- example: Numerical example 1 (Table 1), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.3
- f_number: 1.54
- wavelength_um: 0.55
- reading: AI

## Description

A bright wide-angle lens for a projector with liquid crystal panels, by Canon. A negative front
group and a positive rear group (retrofocus) leave room for the prism that joins the colors. For
focusing only the rear group moves. All surfaces are spherical. The table runs from the screen to
the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm (green), see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.72 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.273 | 2.2 | 1.812 / 25.4 |  |
| 2 | 26.541 | 2.93 | air |  |
| 3 | 36.33 | 6.91 | 1.839 / 37.2 |  |
| 4 | 16212.03 | 0.58 | air |  |
| 5 | 41.354 | 1.55 | 1.605 / 60.6 |  |
| 6 | 14.567 | 7.79 | air |  |
| 7 | -31.099 | 1.2 | 1.489 / 70.2 |  |
| 8 | 29.545 | 3.45 | air |  |
| 9 | 63.761 | 7.86 | 1.839 / 37.2 |  |
| 10 | -46.435 | 12.25 | air |  |
| 11 | 29.008 | 6.69 | 1.699 / 55.5 |  |
| 12 | -41.829 | 0.1 | air |  |
| 13 | 60.779 | 1.2 | 1.573 / 50.8 |  |
| 14 | 19.043 | 6.91 | air |  |
| 15 | -15.709 | 1.05 | 1.812 / 25.4 |  |
| 16 | 33.183 | 7.62 | 1.518 / 64.1 |  |
| 17 | -20.758 | 0.2 | air |  |
| 18 | -279.17 | 3.52 | 1.661 / 50.9 |  |
| 19 | -35.717 | 0.1 | air |  |
| 20 | 42.723 | 6.14 | 1.705 / 41.2 |  |
| 21 | -77.679 | 3.69 | air |  |
| 22 | infinity | 25.61 | 1.518 / 64.1 | prism that joins the colors |
| 23 | infinity | 0.09 | air |  |
| 24 | infinity | 0.23 | 1.763 / 55.0 | glass plate |
| 25 | infinity | 0.09 | air |  |
| 26 | infinity | 0.5 | 1.542 / 65.0 | glass plate |
| 27 | infinity | 0.09 | air |  |
| 28 | infinity | 0.37 | 1.462 / 65.0 | glass plate |
| 29 | infinity | 5.115602 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.3 | mm | 0.11 | printed | head of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a distant screen. The rear group moves by changing the thicknesses of surfaces 10
  and 21; the values for a near screen are not printed.
- The patent prints the indices with three decimals only, so the calculated focal length can be a
  little off.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.5 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. 9 of the 12 glasses are in the glass
  catalogs with this index at 550 nm (green), none at the d line: 1.489 is the glass with 1.48749 at
  the d line.
