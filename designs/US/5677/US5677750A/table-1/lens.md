# Human eye with an eyeglass lens for a short-sighted eye, 3 diopters

- lens: US5677750A/table-1
- source: US5677750A
- example: Table 1 in text.md
- type: eye model with eyeglass lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.12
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
| 1 | 148.23116 | 1.3 | 1.595 / 32 | eyeglass lens |
| 2 | 84.67343 | 12 | air | eyeglass lens, back |
| 3 | 7.7 | 0.5 | 1.376 | cornea |
| 4 | 6.8 | 2.5 | 1.336 | cornea, back |
| 5 | infinity | 0.6 | 1.336 | pupil of the eye |
| 6 | 10 | 0.546 | 1.386 | lens of the eye, outer layer |
| 7 | 7.911 | 2.419 | 1.406 | lens of the eye, core |
| 8 | -5.76 | 0.635 | 1.386 | lens of the eye, outer layer |
| 9 | -6 | 18.36408 | 1.336 | vitreous humor |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object at infinity | 18.36408 | mm | 0.001 | printed | table 1, distance of the retina |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The retina is a sphere with a radius of -12.56408 in the patent. The file has a flat plane there.
- The patent gives no Abbe numbers for the media of the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
