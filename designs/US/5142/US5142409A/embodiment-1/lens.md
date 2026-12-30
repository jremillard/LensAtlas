# Ultraviolet microscope objective, 20x, NA 0.4

- lens: US5142409A/embodiment-1
- source: US5142409A
- example: Embodiment 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- magnification: -0.05
- numerical_aperture: 0.4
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

- Object at a distance of 19.24 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.4 on the side of the specimen.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.787 | 0.167 | 1.50745 | patent surface 15 |
| 2 | -1.215 | 0.009 | air | patent surface 14 |
| 3 | 2.216 | 0.219 | 1.46730 | patent surface 13 |
| 4 | -1.561 | 1.224 | air | patent surface 12 |
| 5 | -1.143 | 0.088 | 1.50745 | patent surface 11 |
| 6 | 0.511 | 0.29 | 1.46730 | patent surface 10 |
| 7 | -1.232 | 0.047 | air | patent surface 9 |
| 8 | 1.068 | 0.333 | 1.46730 | patent surface 8 |
| 9 | -0.513 | 0.088 | 1.50745 | patent surface 7 |
| 10 | 0.491 | 0.087 | air | patent surface 6 |
| 11 | 0.477 | 0.496 | 1.46730 | patent surface 5 |
| 12 | -1.623 | 0.022 | air | patent surface 4 |
| 13 | 0.324 | 0.376 | 1.46730 | patent surface 3 |
| 14 | -0.175 | 0.088 | 1.50745 | patent surface 2 |
| 15 | 0.223 | 0.044 | air | patent surface 1 |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| bf | distance from the last surface to the specimen |  | 0.044 | mm | 0.0015 | printed | d_0 of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the materials only. The indexes at 250 nm are catalog values: quartz 1.50745,
  calcium fluoride 1.46730.
- The distance of the intermediate image is not printed. 19.24 is calculated from the printed
  magnification.
- The lengths are scaled so that the focal length is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
