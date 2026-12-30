# Wide-angle projection lens, 26.9 mm, F/1.54

- lens: US6671102B2/example-3
- source: US6671102B2
- example: Numerical example 3 (Table 3), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.9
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
- Half field: 24.29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 7.98 | 1.699 / 55.5 |  |
| 2 | 146.613 | 0.15 | air |  |
| 3 | 28.222 | 1.55 | 1.489 / 70.2 |  |
| 4 | 16.137 | 7.26 | air |  |
| 5 | -83.696 | 1.2 | 1.610 / 56.8 |  |
| 6 | 19.75 | 4.39 | air |  |
| 7 | 350.088 | 15.38 | 1.839 / 37.2 |  |
| 8 | -60.896 | 7.91 | air |  |
| 9 | 25.276 | 6.15 | 1.699 / 55.5 |  |
| 10 | -56.321 | 1.76 | air |  |
| 11 | 185.058 | 1.2 | 1.677 / 32.1 |  |
| 12 | 21.683 | 7.11 | air |  |
| 13 | -16.112 | 1.05 | 1.694 / 31.1 |  |
| 14 | 54.741 | 6.81 | 1.615 / 58.7 |  |
| 15 | -27.483 | 0.1 | air |  |
| 16 | -73.091 | 3.93 | 1.527 / 56.3 |  |
| 17 | -25.0941028858 | 0.1 | air | asphere |
| 18 | 41.462 | 6.3 | 1.661 / 50.9 |  |
| 19 | -72.28 | 2.89 | air |  |
| 20 | infinity | 25.61 | 1.518 / 64.1 | prism that joins the colors |
| 21 | infinity | 0.09 | air |  |
| 22 | infinity | 0.23 | 1.763 / 55.0 | glass plate |
| 23 | infinity | 0.09 | air |  |
| 24 | infinity | 0.5 | 1.542 / 65.0 | glass plate |
| 25 | infinity | 0.09 | air |  |
| 26 | infinity | 0.37 | 1.462 / 65.0 | glass plate |
| 27 | infinity | 7.42029 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.4592 | 3.775E-06 | 2.799E-08 | -9.221E-11 | 4.848E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.9 | mm | 0.13 | printed | head of Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a distant screen. The rear group moves by changing the thicknesses of surfaces 8
  and 19; the values for a near screen are not printed.
- The patent prints the indices with three decimals only, so the calculated focal length can be a
  little off.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. 9 of the 13 glasses are in the glass
  catalogs with this index at 550 nm (green), none at the d line: 1.489 is the glass with 1.48749 at
  the d line.
