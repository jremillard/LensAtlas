# Micro film reader printer lens, 39.59 mm, magnification 1/25

- lens: US4991946A/embodiment-1
- source: US4991946A
- example: First embodiment, Table 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 39.59
- half_field_deg: 20.3 to 19.94
- magnification: -0.04029
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a machine that shows and prints pages from micro film, by Eastman Kodak. It is a Gauss
lens whose front pair is cemented, so that small errors in thickness matter less. The magnification
changes a little with the distance between the page and the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 8.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d2 | magnification | d13 | half field (deg) |
|---|---|---|---|---|
| 1 | 998.044 | -0.040285 | 24.6343 | 20.3 |
| 2 | 1018.243 | -0.039476 | 24.60219 | 19.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.762 | 1.523/58.8 | glass plate that touches the page |
| 2 | infinity | d2 | air |  |
| 3 | 19.6416 | 1.86 | 1.648/33.9 |  |
| 4 | 10.6482 | 4.5 | 1.713/53.8 |  |
| 5 | 38.6019 | 0.2 | air |  |
| 6 | 10.1979 | 2.66 | 1.755/27.6 |  |
| 7 | 7.7827 | 4.662 | air |  |
| 8 | infinity | 6.145 | air | stop |
| 9 | -10.3662 | 1.65 | 1.625/35.6 |  |
| 10 | -108.48 | 3.21 | 1.713/53.8 |  |
| 11 | -15.1402 | 0.2 | air |  |
| 12 | -207.643 | 3.875 | 1.734/51.7 |  |
| 13 | -25.5152 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.040285 |  | 0.000161 | printed | table |
| magnification_2 | magnification | position 2 | -0.039476 |  | 0.000158 | printed | table |

## Printed but not compared

- Focal length 39.59 mm: it is for the lens without the plate. It follows from the table.

## Notes

- The page touches surface 1. d13 is the calculated distance of the image; the patent does not print
  it.
- The focal length of the lens without the glass plate is 39.59 mm, as the text says.
- The table was read by an AI from the text of the patent and traced before it was taken.
