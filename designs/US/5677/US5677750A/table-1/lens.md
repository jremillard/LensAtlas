# Model of the human eye with a spectacle lens, table 1

- lens: US5677750A/table-1
- source: US5677750A
- example: Table 1 in text.md
- type: eye model
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A nearsighted human eye with its spectacle lens, all in one table, by Hoya. The patent uses it to
calculate what a person sees through the glasses. The lens of the eye has a shell and a denser core.
The retina is a sphere with a radius of 12.5641 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3 mm
  for drawings.
- Field: not given in the text.
- Image: surface 10, sphere with the radius -12.56408.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.23116 | 1.3 | 1.595 / 32 | spectacle lens |
| 2 | 84.67343 | 12 | air |  |
| 3 | 7.7 | 0.5 | 1.376 | cornea |
| 4 | 6.8 | 2.5 | 1.336 | front chamber |
| 5 | infinity | 0.6 | 1.336 | stop, pupil of the eye |
| 6 | 10 | 0.546 | 1.386 | lens of the eye, front shell |
| 7 | 7.911 | 2.419 | 1.406 | lens of the eye, core |
| 8 | -5.76 | 0.635 | 1.386 | lens of the eye, back shell |
| 9 | -6 | 18.36408 | 1.336 | vitreous body |
| 10 | -12.56408 |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance of the paraxial image from surface 9 | object at infinity | 18.36408 | mm | 0.004 | printed | thickness of the vitreous body in Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light from a far point meets exactly on the retina. That proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
