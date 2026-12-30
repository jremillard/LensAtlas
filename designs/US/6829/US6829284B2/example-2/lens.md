# Beam shaper for a blue laser diode, example 2

- lens: US6829284B2/example-2
- source: US6829284B2
- example: Example 2, in text.md
- type: laser beam shaper
- elements: 1
- surfaces: toroid, anamorphic asphere
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.405
- reading: AI

## Description

A tiny lens by Minolta that makes the oval beam of a blue laser diode round. The light spreads twice
as much in y as in x. Behind the lens it spreads almost the same in both, and it seems to come from
one point. The next lens can then use all of it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³, with cx and cy one over the radii.

## System

- Object at a distance of 0.67 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.2.
- Field: object heights up to 0.
- No image: the light leaves as if it came from a point in front of the lens.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | anamorphic asphere | y: infinity, x: -0.23938 | 1 | 1.798952 |  |
| 2 | anamorphic asphere | y: -3.13117, x: -1.065 | -1.783866 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | Kx | Ky | AR | BR | AP | BP |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 5.466200E-01 | -5.565470E+00 | -1 | -1 |
| 2 | 0 | 0 | 1.678910E-03 | 8.135090E-03 | 3.23028 | -0.444868 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_x | numerical aperture behind the lens in x | 0.1 in front of it | 0.14 |  | 0.003 | printed | table of the conditions, in text.md |
| na_y | numerical aperture behind the lens in y | 0.2 in front of it | 0.14 |  | 0.003 | printed | table of the conditions, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture of 0.2 is that in y. In x it is 0.1.
- The point from which the light seems to come lies 2.7839 mm in front of the last surface, in x and
  in y. For the light at the edge of the beam it moves by less than 0.003 mm. That proves the table.
- Numerical aperture behind the lens in the trace: 0.138 in x and 0.138 in y. The patent prints 0.14
  for both.
- The table was read by an AI from the text of the patent and traced before it was taken.
