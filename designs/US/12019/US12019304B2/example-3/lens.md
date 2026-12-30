# Binoculars with image stabilization, 10x, 10 elements

- lens: US12019304B2/example-3
- source: US12019304B2
- example: Example 3, in text.md
- type: binocular telescope
- elements: 12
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

A binocular telescope by NIKON CORPORATION from the patent "Observation optical system". It has 10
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
| 1 | infinity | 7.1 | 10.5 |
| 2 | 3000 | 10.1 | 7.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.5 | 1.7205 / 34.7 | element 1 |
| 2 | 28 | 4.8 | 1.603 / 65.4 | element 2 |
| 3 | -480 | 0.5 | air |  |
| 4 | 26.8 | 4.5 | 1.4875 / 70.3 | element 3 |
| 5 | 315 | d5 | air |  |
| 6 | 250.8 | 2.4 | 1.5174 / 52.2 | element 4 |
| 7 | 87.3 | d7 | air |  |
| 8 | -180 | 1.2 | 1.6968 / 55.5 | element 5 |
| 9 | 21.1 | 6.4 | air |  |
| 10 | infinity | 20.2 | 1.5688 / 56 | auxiliary prism, unfolded |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 32.5 | 1.5168 / 64.1 | roof prism, unfolded |
| 13 | infinity | 15.5 | air |  |
| 14 | -28.4 | 1.3 | 1.8052 / 25.4 | element 6 |
| 15 | 107 | 5.5 | 1.5891 / 61.2 | element 7 |
| 16 | -14.6 | 0.2 | air |  |
| 17 | infinity | 1.2 | 1.8467 / 23.8 | element 8 |
| 18 | 16.8 | 6 | 1.5891 / 61.2 | element 9 |
| 19 | -23.5 | 0.2 | air |  |
| 20 | 15.3 | 4.4 | 1.6968 / 55.5 | element 10 |
| 21 | infinity | 13.8 | air |  |
| 22 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of surfaces 1 to 9 |  | 129.8 | mm | 1.3 | printed | table 3 in text.md |
| f1 | focal length of surfaces 1 to 5 |  | 39.7 | mm | 0.4 | printed | table 3 in text.md |
| f2 | focal length of surfaces 6 and 7 |  | -260 | mm | 2.6 | printed | table 3 in text.md |
| f3 | focal length of surfaces 8 to 9 |  | -27 | mm | 0.27 | printed | table 3 in text.md |
| f12 | focal length of surfaces 1 to 7 |  | 44 | mm | 0.44 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one decimal. Therefore the light does not leave exactly parallel: at both
  distances the eye would have to focus by 2.5 dioptres, which the focusing ring takes away.
- The near setting is calculated from the text: for an object at 3 m the lens with the surfaces 6
  and 7 moves by 3 mm. With that the light leaves as for an object at infinity (-2.5 against -2.5
  dioptres).
- Angular magnification calculated from the table: 9.9. The patent does not print it here.
- Against shake the lens group in front of the prisms (surfaces 8 to 9) moves sideways by 0.6 mm,
  which corrects 0.52 degrees. The table is the centered state.
- The printed focal length f belongs to the objective alone, surfaces 1 to 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
