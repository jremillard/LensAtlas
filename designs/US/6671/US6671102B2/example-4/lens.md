# Wide-angle projection lens, 21.9 mm, F/1.54

- lens: US6671102B2/example-4
- source: US6671102B2
- example: Numerical example 4 (Table 4), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.9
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
- Half field: 29.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.92 | 5.37 | 1.699 / 55.5 |  |
| 2 | -424.787 | 0.3 | air |  |
| 3 | 74.31 | 1.7 | 1.489 / 70.2 |  |
| 4 | 17.132 | 9.55 | air |  |
| 5 | -33.976 | 1.25 | 1.574 / 53.0 |  |
| 6 | 33.018 | 4.86 | air |  |
| 7 | 152.349 | 6.08 | 1.839 / 37.2 |  |
| 8 | -48.861 | 4.33 | air |  |
| 9 | 80.815 | 3.22 | 1.839 / 37.2 |  |
| 10 | -127.457 | 13.24 | air |  |
| 11 | 30.306 | 4.65 | 1.699 / 55.5 |  |
| 12 | -52.536 | 0.15 | air |  |
| 13 | 54.818 | 0.85 | 1.768 / 26.5 |  |
| 14 | 18.17 | 7.64 | air |  |
| 15 | -14.986 | 1.1 | 1.854 / 23.9 |  |
| 16 | 39.555 | 7.65 | 1.591 / 61.1 |  |
| 17 | -22.056 | 0.26 | air |  |
| 18 | 199.557 | 5.19 | 1.696 / 53.2 |  |
| 19 | -38.866 | 0.1 | air |  |
| 20 | 59.738 | 4.99 | 1.854 / 23.9 |  |
| 21 | -117.392 | 3.14 | air |  |
| 22 | infinity | 26.32 | 1.518 / 64.1 | prism that joins the colors |
| 23 | infinity | 4.76 | air |  |
| 24 | infinity | 0.04932864 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.9 | mm | 0.11 | printed | head of Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a distant screen. The rear group moves by changing the thicknesses of surfaces 8
  and 21; the values for a near screen are not printed.
- The patent prints the indices with three decimals only, so the calculated focal length can be a
  little off.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.8 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 9 glasses are in the glass catalogs with
  this index at 550 nm (green), none at the d line: 1.489 is the glass with 1.48749 at the d line.
