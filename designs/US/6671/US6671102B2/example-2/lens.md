# Wide-angle projection lens, 21.5 mm, F/1.54

- lens: US6671102B2/example-2
- source: US6671102B2
- example: Numerical example 2 (Table 2), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.5
- f_number: 1.54
- wavelength_um: 0.55
- reading: AI

## Description

A bright wide-angle lens for a projector with liquid crystal panels, by Canon. A negative front
group and a positive rear group (retrofocus) leave room for the prism that joins the colors. For
focusing only the rear group moves. One surface is aspheric. The table runs from the screen to the
panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.51 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.638 | 2.2 | 1.812 / 25.4 |  |
| 2 | 26.646 | 2.92 | air |  |
| 3 | 38.834 | 6.05 | 1.839 / 37.2 |  |
| 4 | -1115.835 | 2.47 | air |  |
| 5 | 62.993 | 1.55 | 1.518 / 64.1 |  |
| 6 | 14.301 | 6.83 | air |  |
| 7 | -32.483 | 1.2 | 1.489 / 70.2 |  |
| 8 | 28.561 | 2.21 | air |  |
| 9 | 44.422 | 12.94 | 1.839 / 37.2 |  |
| 10 | -47.261 | 9.3 | air |  |
| 11 | 28.938 | 6.03 | 1.699 / 55.5 |  |
| 12 | -40.3 | 0.1 | air |  |
| 13 | 305.787 | 1.2 | 1.624 / 36.3 |  |
| 14 | 21.61 | 7.21 | air |  |
| 15 | -15.35 | 1.05 | 1.768 / 26.5 |  |
| 16 | 39.21 | 6.98 | 1.605 / 60.6 |  |
| 17 | -25.194 | 0.2 | air |  |
| 18 | -1602.563 | 3.4 | 1.527 / 56.3 |  |
| 19 | -35.0877192982 | 0.1 | air | asphere |
| 20 | 56.824 | 6.3 | 1.705 / 41.2 |  |
| 21 | -44.379 | 3.84 | air |  |
| 22 | infinity | 25.61 | 1.518 / 64.1 | prism that joins the colors |
| 23 | infinity | 0.09 | air |  |
| 24 | infinity | 0.23 | 1.763 / 55.0 | glass plate |
| 25 | infinity | 0.09 | air |  |
| 26 | infinity | 0.5 | 1.542 / 65.0 | glass plate |
| 27 | infinity | 0.09 | air |  |
| 28 | infinity | 0.37 | 1.462 / 65.0 | glass plate |
| 29 | infinity | 4.727003 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -1.249 | 4.418E-06 | 2.447E-08 | -7.001E-11 | 2.413E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.5 | mm | 0.11 | printed | head of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a distant screen. The rear group moves by changing the thicknesses of surfaces 10
  and 21; the values for a near screen are not printed.
- The patent prints the indices with three decimals only, so the calculated focal length can be a
  little off.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. 9 of the 13 glasses are in the glass
  catalogs with this index at 550 nm (green), none at the d line: 1.489 is the glass with 1.48749 at
  the d line.
