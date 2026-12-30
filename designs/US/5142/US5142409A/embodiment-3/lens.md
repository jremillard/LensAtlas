# Ultraviolet microscope objective, 20x, NA 0.4

- lens: US5142409A/embodiment-3
- source: US5142409A
- example: Embodiment 3
- type: microscope objective
- elements: 10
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

- Object at a distance of 18.45 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.4 on the side of the specimen.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.884 | 0.221 | 1.50745 | patent surface 16 |
| 2 | -1.536 | 0.012 | air | patent surface 15 |
| 3 | 2.283 | 0.291 | 1.46730 | patent surface 14 |
| 4 | -1.721 | 1.566 | air | patent surface 13 |
| 5 | -0.851 | 0.116 | 1.50745 | patent surface 12 |
| 6 | 0.599 | 0.384 | 1.46730 | patent surface 11 |
| 7 | -1.233 | 0.061 | air | patent surface 10 |
| 8 | 1.905 | 0.116 | 1.50745 | patent surface 9 |
| 9 | 0.489 | 0.442 | 1.46730 | patent surface 8 |
| 10 | -0.528 | 0.116 | 1.50745 | patent surface 7 |
| 11 | 5.352 | 0.012 | air | patent surface 6 |
| 12 | 0.692 | 0.233 | 1.46730 | patent surface 5 |
| 13 | -2.107 | 0.006 | air | patent surface 4 |
| 14 | 0.49 | 0.494 | 1.46730 | patent surface 3 |
| 15 | -0.299 | 0.116 | 1.50745 | patent surface 2 |
| 16 | 0.267 | 0.058 | air | patent surface 1 |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| bf | distance from the last surface to the specimen |  | 0.058 | mm | 0.00174 | printed | d_0 of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the materials only. The indexes at 250 nm are catalog values: quartz 1.50745,
  calcium fluoride 1.46730.
- The distance of the intermediate image is not printed. 18.45 is calculated from the printed
  magnification.
- The lengths are scaled so that the focal length is 1.
- The thickness d_8 is printed as "0.1", the material and then "16". It is read as 0.116, like the
  other quartz lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
