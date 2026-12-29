# Microscope objective 100x, NA 0.95, dry

- lens: US6188514B1/table-1
- source: US6188514B1
- example: Table 1, figure 3, in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- magnification: 100
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: AI

## Description

A strong dry microscope objective without a cover glass, by Olympus. It is the usual objective that
the patent uses to show its color-separating elements for confocal microscopes. It works with the
image-forming lens of Table 2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.42.
- Field: not given in the text.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1181 | 1.7 | 1.80518 / 25.43 | patent surface 23 |
| 2 | -9.341 | 1.5744 | 1.77250 / 49.60 | patent surface 22 |
| 3 | 5.3868 | 4.5626 | air | patent surface 21 |
| 4 | -5.2173 | 1.8812 | 1.78650 / 50.00 | patent surface 20 |
| 5 | 9.4136 | 3.2 | 1.49700 / 81.61 | patent surface 19 |
| 6 | -4.5949 | 1 | air | patent surface 18 |
| 7 | -4.696 | 1.0001 | 1.51633 / 64.15 | patent surface 17 |
| 8 | 9.4406 | 5.5 | 1.43875 / 94.97 | patent surface 16 |
| 9 | -5.5507 | 1.3 | 1.52944 / 51.72 | patent surface 15 |
| 10 | -13.4472 | 0.2 | air | patent surface 14 |
| 11 | 147.8112 | 2.5 | 1.56907 / 71.30 | patent surface 13 |
| 12 | -15.2753 | 0.3 | air | patent surface 12 |
| 13 | 18.4308 | 5.2 | 1.43875 / 94.97 | patent surface 11 |
| 14 | -9.2329 | 1.2 | 1.61340 / 43.84 | patent surface 10 |
| 15 | -57.3942 | 0.2 | air | patent surface 9 |
| 16 | 9.6473 | 6.2 | 1.43875 / 94.97 | patent surface 8 |
| 17 | -10.2264 | 1 | 1.52944 / 51.72 | patent surface 7 |
| 18 | 64.2877 | 0.2 | air | patent surface 6 |
| 19 | 7.6238 | 5.5 | 1.61800 / 63.39 | patent surface 5 |
| 20 | -7.1166 | 1.1 | 1.61340 / 43.84 | patent surface 4 |
| 21 | 10.6925 | 0.1416 | air | patent surface 3 |
| 22 | 2.1326 | 1.77 | 1.88300 / 40.78 | patent surface 2 |
| 23 | 2.2936 | 0.77 | air | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.0072 | printed | text on figure 3 |
| bf | working distance |  | 0.77 | mm | 0.01 | printed | text on figure 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 55507 for the radius r15. That is a misprint of 5.5507: with it the focal
  length, the working distance and the sharpness all fit.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
