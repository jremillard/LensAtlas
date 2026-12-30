# Contact lens for a microscope that looks into the cornea, NA 0.85

- lens: US6142630A/lens-40
- source: US6142630A
- example: Table 1, lens 40, FIG. 3 in text.md
- type: microscope contact lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of four cemented elements that is set on the eye. A long-distance microscope objective in
front of it (20 times, NA 0.40) sends converging light into it, and together they look at the cells
of the cornea with a numerical aperture of about 0.85. When the objective moves by 3 mm, the focus
goes through the whole thickness of the cornea and stays sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints the indices with two decimals only. The values here are those of the named
  glasses from the data sheets of Schott at 587.6 nm; 1.336 for the tears and 1.376 for the cornea
  are printed in the text. The Abbe numbers are the printed ones.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | image distance |
|---|---|---|
| 1 | -16.6 | 0 |
| 2 | -19.4 | 0.771 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.999 | 3.26 | 1.75398 / 52.4 | LAK33 |
| 2 | 13.78 | 2.2 | 1.80601 / 34.2 | LASF33 |
| 3 | 3.85 | 5.83 | 1.80318 / 46.4 | LASFN30 |
| 4 | 6.38 | 1.47 | 1.45846 / 67.8 | fused silica |
| 5 | 7.69 | 0.01 | 1.336 / 55.2 | tears |
| 6 | 7.77 | image distance | 1.376 / 63.3 | cornea |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus_1 | distance of the paraxial focus behind surface 6 (front of the cornea) | position 1 | 0 | mm | 0.01 | printed | text: range of focus from the front of the cornea, text.md |
| focus_2 | distance of the paraxial focus behind surface 6 (front of the cornea) | position 2 | 0.77 | mm | 0.01 | printed | thickness of the cornea in Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is a virtual one: the light of an objective in front runs towards a point behind
  surface 1. The distance is therefore negative.
- The two object distances are printed as L. With 16.6 the light meets exactly on the front of the
  cornea, with 19.4 exactly on its back, 0.77 behind. That proves the table.
- The radius of surface 1 is printed as 10.00 in Table 1 and as 9.999 in the text; 9.999 is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
