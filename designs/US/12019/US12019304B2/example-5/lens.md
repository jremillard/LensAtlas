# Binoculars with image stabilization, 10x, 11 elements

- lens: US12019304B2/example-5
- source: US12019304B2
- example: Example 5, in text.md
- type: binocular telescope
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A binocular telescope by NIKON CORPORATION from the patent "Observation optical system". It has 11
elements with spherical surfaces only. It is one side of binoculars with image stabilization: an
objective of three groups, two prisms that turn the image upright, and an eyepiece. The prisms stand
here as plane blocks of glass. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. Use an entrance pupil of 28 mm for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel.

| position | object distance | d5 | d7 |
|---|---|---|---|
| 1 | infinity | 13.2 | 7 |
| 2 | 3000 | 10.02 | 10.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84 | 6 | 1.5168 / 64.1 | element 1 |
| 2 | -42.1 | 1.5 | 1.7205 / 34.7 | element 2 |
| 3 | -188.4 | 0.5 | air |  |
| 4 | 36.8 | 5.2 | 1.5168 / 64.1 | element 3 |
| 5 | -599 | d5 | air |  |
| 6 | 44.9 | 2.4 | 1.5168 / 64.1 | element 4 |
| 7 | 62 | d7 | air |  |
| 8 | -213.2 | 1.3 | 1.8052 / 25.3 | element 5 |
| 9 | -118.3 | 1 | 1.717 / 48 | element 6 |
| 10 | 22.9 | 10 | air |  |
| 11 | infinity | 21.9 | 1.5688 / 56 | auxiliary prism, unfolded |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 36.4 | 1.5168 / 64.1 | roof prism, unfolded |
| 14 | infinity | 4.7 | air |  |
| 15 | -33 | 1.5 | 1.5168 / 64.1 | element 7 |
| 16 | 160 | 10.6 | air |  |
| 17 | -143.6 | 5 | 1.6968 / 55.5 | element 8 |
| 18 | -17.8 | 0.2 | air |  |
| 19 | -258.5 | 1.5 | 1.8467 / 23.8 | element 9 |
| 20 | 15.3 | 8 | 1.603 / 65.5 | element 10 |
| 21 | -36.5 | 0.2 | air |  |
| 22 | 16.5 | 5.7 | 1.6204 / 60.1 | element 11 |
| 23 | -149.1 | 14.4 | air |  |
| 24 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of surfaces 1 to 10 |  | 135.8 | mm | 1.4 | printed | table 5 in text.md |
| f1 | focal length of surfaces 1 to 5 |  | 51 | mm | 0.51 | printed | table 5 in text.md |
| f2 | focal length of surfaces 6 and 7 |  | 300 | mm | 3 | printed | table 5 in text.md |
| f3 | focal length of surfaces 8 to 10 |  | -29 | mm | 0.29 | printed | table 5 in text.md |
| f12 | focal length of surfaces 1 to 7 |  | 45.4 | mm | 0.45 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one decimal. Therefore the light does not leave exactly parallel: at both
  distances the eye would have to focus by 2.7 dioptres, which the focusing ring takes away.
- The near setting is calculated from the text: for an object at 3 m the lens with the surfaces 6
  and 7 moves by -3.18 mm. With that the light leaves as for an object at infinity (-2.8 against
  -2.7 dioptres).
- Angular magnification calculated from the table: 10.0. The patent does not print it here.
- Against shake the lens group in front of the prisms (surfaces 8 to 10) moves sideways by 0.6 mm,
  which corrects 0.5 degrees. The table is the centered state.
- The printed focal length f belongs to the objective alone, surfaces 1 to 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
