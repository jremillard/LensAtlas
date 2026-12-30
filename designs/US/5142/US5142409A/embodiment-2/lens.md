# Ultraviolet microscope objective, 20x, NA 0.4

- lens: US5142409A/embodiment-2
- source: US5142409A
- example: Embodiment 2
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

- Object at a distance of 19.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.4 on the side of the specimen.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.846 | 0.225 | 1.50745 | patent surface 15 |
| 2 | 18.791 | 0.277 | 1.46730 | patent surface 14 |
| 3 | -1.192 | 0.462 | air | patent surface 13 |
| 4 | 1.656 | 0.324 | 1.46730 | patent surface 12 |
| 5 | -8.381 | 1.641 | air | patent surface 11 |
| 6 | 1.634 | 0.341 | 1.41892 | patent surface 10 |
| 7 | -0.792 | 0.093 | 1.50745 | patent surface 9 |
| 8 | 0.499 | 0.231 | 1.46730 | patent surface 8 |
| 9 | -4.795 | 0.009 | air | patent surface 7 |
| 10 | 0.985 | 0.195 | 1.46730 | patent surface 6 |
| 11 | -0.742 | 0.114 | 1.50745 | patent surface 5 |
| 12 | 1.58 | 0.019 | air | patent surface 4 |
| 13 | 0.327 | 0.423 | 1.41892 | patent surface 3 |
| 14 | -1.532 | 0.121 | 1.50745 | patent surface 2 |
| 15 | 0.281 | 0.052 | air | patent surface 1 |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table header |
| bf | distance from the last surface to the specimen |  | 0.052 | mm | 0.00156 | printed | d_0 of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the materials only. The indexes at 250 nm are catalog values: quartz 1.50745,
  calcium fluoride 1.46730, lithium fluoride 1.41892.
- The distance of the intermediate image is not printed. 19.49 is calculated from the printed
  magnification.
- The lengths are scaled so that the focal length is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
