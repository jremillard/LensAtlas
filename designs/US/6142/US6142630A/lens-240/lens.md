# Contact lens for a microscope that looks at the lens of the eye, NA 0.7

- lens: US6142630A/lens-240
- source: US6142630A
- example: Table 1, lens 240, FIG. 7 in text.md
- type: microscope contact lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of four cemented elements that is set on the eye. A long-distance microscope objective in
front of it (Nikon, 20 times, NA 0.35) sends converging light into it, and together they look at the
front of the crystalline lens of the eye with a numerical aperture of about 0.7. When the objective
moves, the focus follows the depth of the front chamber of the eye and stays sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints the indices with two decimals only. The values here are those of the named
  glasses from the data sheets of Schott at 587.6 nm; 1.336 for the tears and 1.376 for the cornea
  are printed in the text. The Abbe numbers are the printed ones.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.35.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | image distance |
|---|---|---|
| 1 | -12.7 | 1.753 |
| 2 | -17.45 | 3.205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.79 | 1.93 | 1.691 / 54.7 | LAK9 |
| 2 | 9.5 | 1.54 | 1.69895 / 30.1 | SF15 |
| 3 | 4.23 | 2.66 | 1.69673 / 56.4 | LAK31 |
| 4 | 9.05 | 1.17 | 1.50137 / 56.4 | K10 |
| 5 | 7.69 | 0.1 | 1.336 / 55.2 | tears |
| 6 | 7.77 | 0.5 | 1.376 / 63.3 | cornea |
| 7 | 6.8 | image distance | 1.336 / 55.2 | aqueous humor |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| anterior_depth_2 | distance of the paraxial focus behind surface 7 (back of the cornea) | position 2 | 3.3 | mm | 0.15 | printed | text: sharp for depths of the front chamber from 2.5 to 3.3 mm, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is a virtual one: the light of an objective in front runs towards a point behind
  surface 1. The distance is therefore negative.
- The object distances are the ends of the printed range 1.63 to 2.24 of L / r, with r = 7.79. The
  text gives a sharp image for depths of the front chamber of 2.5 to 3.3 mm. In the table all rays
  of NA 0.35 meet within 0.007 mm along the axis at 2.5 mm, and within 0.0014 mm at 3.2 mm. That
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
