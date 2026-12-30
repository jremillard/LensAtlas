# Human eye with an eyeglass lens for a short-sighted eye, 6 diopters

- lens: US5677750A/table-2
- source: US5677750A
- example: Table 2 in text.md
- type: eye model with eyeglass lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.33
- wavelength_um: 0.5876
- reading: AI

## Description

A model of the human eye behind an eyeglass lens, by Hoya. A program uses it to calculate what a
person with these glasses sees. The eye is a little too long, and the eyeglass lens puts the focus
back onto the retina.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 388.80249 | 1.3 | 1.5 | eyeglass lens |
| 2 | 68.58711 | 12 | air | eyeglass lens, back |
| 3 | 7.7 | 0.5 | 1.376 | cornea |
| 4 | 6.8 | 2.5 | 1.336 | cornea, back |
| 5 | infinity | 0.6 | 1.336 | pupil of the eye |
| 6 | 10 | 0.546 | 1.386 | lens of the eye, outer layer |
| 7 | 7.911 | 2.419 | 1.406 | lens of the eye, core |
| 8 | -5.76 | 0.635 | 1.386 | lens of the eye, outer layer |
| 9 | -6 | 19.57135 | 1.336 | vitreous humor |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object at infinity | 19.57135 | mm | 0.001 | printed | table 2, distance of the retina |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The retina is a sphere with a radius of -13.77135 in the patent. The file has a flat plane there.
- The patent gives no Abbe numbers for the media of the eye.
- The subtotals of table 2 are 0.3 short behind the eyeglass lens (13.000 for 1.3 + 12.0). The line
  S5 of the table names the index 1.386 and the thickness 0.546, those of the next line. The table
  of example 1 and the subtotals have 0.6 there, and the index is 1.336. The calculated focus lies
  on the retina within 0.0005 with these numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
