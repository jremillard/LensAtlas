# Stereo microscope objective, 6 elements, 75 mm

- lens: US6809861B2/table-1-1-objective
- source: US6809861B2
- example: Table 1-1, surfaces 1 to 10, in text.md
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 75
- numerical_aperture: 0.139
- wavelength_um: 0.48
- reading: AI

## Description

The common objective of a stereo microscope by Olympus Corporation, from the patent "Optical
apparatus". It makes the light of the sample parallel for both eyes, and the light that excites the
fluorescence goes to the sample through it too. The focal length is 75 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 58.1909 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.139.
- Field: object heights up to 13.1.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -356.6844 | 10 | 1.49267 / 70.23 | element 1 |
| 2 | -73.9885 | 2 | air |  |
| 3 | 401.3396 | 7 | 1.68884 / 32.1 | element 2 |
| 4 | 84.827 | 16 | 1.50157 / 81.61 | element 3 |
| 5 | -131.2216 | 3 | air |  |
| 6 | 53.5032 | 24.709 | 1.50158 / 81.54 | element 4 |
| 7 | -53.5032 | 6.7 | 1.52236 / 64.14 | element 5 |
| 8 | 46.6622 | 6 | air |  |
| 9 | 151.0921 | 9 | 1.49268 / 70.21 | element 6 |
| 10 | -151.0921 | 20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front_focus | distance of the object from surface 1 for which the light leaves parallel |  | 58.1909 | mm | 0.3 | printed | Table 1-1 |
| f | focal length |  | 75 | mm | 0.3 | printed | lens table of Table 1-1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is that of the strongest magnification. At the weakest one it is 0.0276.
- Field: the field number 22 divided by the weakest magnification 0.84 is a diameter of 26.2 mm.
- The rest of the table is the illumination, see table-1-1-illumination.
- The table was read by an AI from the text of the patent and traced before it was taken.
