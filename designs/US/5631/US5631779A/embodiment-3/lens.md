# Microscope objective 50 times, NA 0.75, with 1 diffractive surface

- lens: US5631779A/embodiment-3
- source: US5631779A
- example: Embodiment 3 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves help
to correct the colors. It magnifies 50 times and has a numerical aperture of 0.75. It is drawn from
the tube to the specimen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 587.6 nm, as printed.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.4.
- Field: image heights up to 0.265.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1697 | 1.8 | 1.498 / 65.03 | patent surface 19, element 1 |
| 2 | 7.0308 | 4.0127 | air | patent surface 18 |
| 3 | 18.2382 | 1.8 | 1.498 / 65.03 | patent surface 17, element 2 |
| 4 | 8.897 | 3.5584 | 1.596 / 39.21 | patent surface 16, element 3 |
| 5 | -24.5125 | 9.5097 | air | patent surface 15 |
| 6 | 28.0713 | 3.4719 | 1.487 / 70.21 | patent surface 14, element 4 |
| 7 | -10.7283 | 1.8 | 1.596 / 39.29 | patent surface 13, element 5 |
| 8 | 10.5398 | 3.6611 | 1.487 / 70.21 | patent surface 12, element 6 |
| 9 | -20.2252 | 0.1 | air | patent surface 11 |
| 10 | infinity | 1 | 1.516 / 64.15 | patent surface 9, diffractive |
| 11 | infinity | 0.1 | air | patent surface 8 |
| 12 | 15.6408 | 4.4396 | 1.487 / 70.21 | patent surface 7, element 7 |
| 13 | -6.583 | 1.8 | 1.596 / 39.29 | patent surface 6, element 8 |
| 14 | 28.7293 | 0.1 | air | patent surface 5 |
| 15 | 9.1604 | 3.3974 | 1.487 / 70.21 | patent surface 4, element 9 |
| 16 | -16.9526 | 0.1 | air | patent surface 3 |
| 17 | 3.4762 | 4.0409 | 1.678 / 55.34 | patent surface 2, element 10 |
| 18 | 2.269 | 0.9498 | air | patent surface 1, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 10 | -0.0008682817 | 8.85874e-06 | -3.73681e-07 | 1.71463e-08 | -4.55259e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0171 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.9498 | mm | 0.045 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, so the calculated focus is up to 0.04 mm off.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 between the flat side of the plate and a surface with a very large radius. Here
  they are an ordinary diffractive surface on the flat side; its terms are (index - 1) times the
  shape of the layer.
- Magnification 50 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
