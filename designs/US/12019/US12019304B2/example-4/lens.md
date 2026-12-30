# Binoculars with image stabilization, 10x, 11 elements

- lens: US12019304B2/example-4
- source: US12019304B2
- example: Example 4, in text.md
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
| 1 | infinity | 12.3 | 10.6 |
| 2 | 3000 | 6.57 | 16.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.2 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 36.2 | 5.6 | 1.5891 / 61.2 | element 2 |
| 3 | -222.7 | 0.5 | air |  |
| 4 | 31.3 | 5 | 1.4875 / 70.3 | element 3 |
| 5 | 174.1 | d5 | air |  |
| 6 | 83.6 | 2.4 | 1.5174 / 52.2 | element 4 |
| 7 | 120 | d7 | air |  |
| 8 | -200 | 1.2 | 1.603 / 65.4 | element 5 |
| 9 | 23.3 | 10 | air |  |
| 10 | infinity | 21.9 | 1.5688 / 56 | auxiliary prism, unfolded |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 36.4 | 1.5168 / 64.1 | roof prism, unfolded |
| 13 | infinity | 5 | air |  |
| 14 | -21 | 2.5 | 1.8052 / 25.4 | element 6 |
| 15 | -12 | 1 | 1.5168 / 64.1 | element 7 |
| 16 | infinity | 9.5 | air |  |
| 17 | -191 | 4.4 | 1.5891 / 61.2 | element 8 |
| 18 | -21 | 0.2 | air |  |
| 19 | infinity | 1.3 | 1.8467 / 23.8 | element 9 |
| 20 | 17.6 | 7.5 | 1.5891 / 61.2 | element 10 |
| 21 | -29.5 | 0.2 | air |  |
| 22 | 20.4 | 5 | 1.6968 / 55.5 | element 11 |
| 23 | -91.6 | 15.2 | air |  |
| 24 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of surfaces 1 to 9 |  | 135.8 | mm | 1.4 | printed | table 4 in text.md |
| f1 | focal length of surfaces 1 to 5 |  | 54.8 | mm | 0.55 | printed | table 4 in text.md |
| f2 | focal length of surfaces 6 and 7 |  | 520 | mm | 5.2 | printed | table 4 in text.md |
| f3 | focal length of surfaces 8 to 9 |  | -34.5 | mm | 0.35 | printed | table 4 in text.md |
| f12 | focal length of surfaces 1 to 7 |  | 50.8 | mm | 0.51 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one decimal. Therefore the light does not leave exactly parallel: at both
  distances the eye would have to focus by 2.2 dioptres, which the focusing ring takes away.
- The near setting is calculated from the text: for an object at 3 m the lens with the surfaces 6
  and 7 moves by -5.73 mm. With that the light leaves as for an object at infinity (2.2 against 2.2
  dioptres).
- Angular magnification calculated from the table: 10.0. The patent does not print it here.
- Against shake the lens group in front of the prisms (surfaces 8 to 9) moves sideways by 0.6 mm,
  which corrects 0.42 degrees. The table is the centered state.
- The printed focal length f belongs to the objective alone, surfaces 1 to 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
