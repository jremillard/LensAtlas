# Ultraviolet microscope objective, 10x, NA 0.2

- lens: US5142409A/embodiment-4
- source: US5142409A
- example: Embodiment 4
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- magnification: -0.1
- numerical_aperture: 0.2
- wavelength_um: 0.25
- reading: AI

## Description

A microscope objective for deep ultraviolet light of 250 nm, for looking at computer chips and at
living cells. All lenses are quartz or fluoride crystal, which let this light through; pairs and
triplets are cemented. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 250 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at a distance of 10.46 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.2 on the side of the specimen.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.706 | 0.105 | 1.50745 | patent surface 15 |
| 2 | -0.962 | 0.011 | air | patent surface 14 |
| 3 | 1.963 | 0.21 | 1.46730 | patent surface 13 |
| 4 | -1.696 | 1.088 | air | patent surface 12 |
| 5 | -48.894 | 0.07 | 1.50745 | patent surface 11 |
| 6 | 0.493 | 0.21 | 1.46730 | patent surface 10 |
| 7 | -2.84 | 0.035 | air | patent surface 9 |
| 8 | 6.42 | 0.07 | 1.50745 | patent surface 8 |
| 9 | 0.451 | 0.249 | 1.46730 | patent surface 7 |
| 10 | -0.468 | 0.07 | 1.50745 | patent surface 6 |
| 11 | 3.479 | 0.007 | air | patent surface 5 |
| 12 | 0.603 | 0.488 | 1.46730 | patent surface 4 |
| 13 | -8.339 | 0.007 | air | patent surface 3 |
| 14 | 0.511 | 0.477 | 1.50745 | patent surface 2 |
| 15 | 0.235 | 0.049 | air | patent surface 1 |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| bf | distance from the last surface to the specimen |  | 0.049 | mm | 0.0015 | printed | d_0 of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the materials only. The indexes at 250 nm are catalog values: quartz 1.50745,
  calcium fluoride 1.46730.
- The distance of the intermediate image is not printed. 10.46 is calculated from the printed
  magnification.
- The lengths are scaled so that the focal length is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
