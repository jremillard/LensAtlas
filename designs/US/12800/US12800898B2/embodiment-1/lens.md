# Microscope objective, 18 elements, 9 mm, NA 0.85

- lens: US12800898B2/embodiment-1
- source: US12800898B2
- example: Embodiment 1
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Microscope
objective lens". It has 18 elements with spherical surfaces only. The focal length is 9 mm, the
numerical aperture on the side of the specimen 0.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.3.
- Field: image heights up to 0.65.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6 | 4.334 | 1.8042 / 46.5 | element 1 |
| 2 | -50.214 | 0 | air |  |
| 3 | -50.214 | 1.4 | 1.5503 / 75.5 | element 2 |
| 4 | 14.894 | 2.661 | air |  |
| 5 | -36.931 | 1.4 | 1.5928 / 68.63 | element 3 |
| 6 | 13.971 | 3.624 | air |  |
| 7 | -10.741 | 1.4 | 1.4875 / 70.23 | element 4 |
| 8 | 15.632 | 0 | air |  |
| 9 | 15.632 | 6.8 | 1.437 / 95.1 | element 5 |
| 10 | -10.006 | 0 | air |  |
| 11 | -10.006 | 1.5 | 1.72 / 50.23 | element 6 |
| 12 | -18.297 | 0.2 | air |  |
| 13 | 242.992 | 3.973 | 1.497 / 81.61 | element 7 |
| 14 | -23.355 | 0.1 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 38.797 | 7.051 | 1.437 / 95.1 | element 8 |
| 17 | -15.621 | 0 | air |  |
| 18 | -15.621 | 1.8 | 1.6968 / 55.46 | element 9 |
| 19 | -102.471 | 0.627 | air |  |
| 20 | 46.782 | 5.138 | 1.437 / 95.1 | element 10 |
| 21 | -30.592 | 0.651 | air |  |
| 22 | 30.669 | 5.353 | 1.437 / 95.1 | element 11 |
| 23 | -28.098 | 0 | air |  |
| 24 | -28.098 | 1.8 | 1.7725 / 49.62 | element 12 |
| 25 | 71.892 | 0.2 | air |  |
| 26 | 18.017 | 4.218 | 1.497 / 81.61 | element 13 |
| 27 | 848.901 | 0.2 | air |  |
| 28 | 11.563 | 5.674 | 1.497 / 81.61 | element 14 |
| 29 | -27.466 | 0 | air |  |
| 30 | -27.466 | 1.4 | 1.7995 / 42.22 | element 15 |
| 31 | 28.757 | 0 | air |  |
| 32 | 28.757 | 2.3 | 1.5503 / 75.5 | element 16 |
| 33 | -71.927 | 0.2 | air |  |
| 34 | 7.737 | 3.064 | 1.9004 / 37.37 | element 17 |
| 35 | -20.054 | 0 | air |  |
| 36 | -20.054 | 1.4 | 1.8042 / 46.5 | element 18 |
| 37 | 4.892 | 1.08 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | Table 5, f |

## Printed but not compared

- Distance of 1.08 after the last surface: the paraxial focus is at 1.3159. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent contradicts itself about the working distance: 1.08 in the lens table, which is used
  here, and 1.38 in Table 5.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
