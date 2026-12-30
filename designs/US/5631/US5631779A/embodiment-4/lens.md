# Microscope objective 50 times, NA 0.75, with 1 diffractive surface

- lens: US5631779A/embodiment-4
- source: US5631779A
- example: Embodiment 4 in text.md
- type: microscope objective
- elements: 7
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
| 1 | -17.4388 | 2.7072 | 1.498 / 65.03 | patent surface 15, element 1 |
| 2 | 6.5185 | 3.0881 | air | patent surface 14 |
| 3 | 11.7643 | 6 | 1.596 / 39.29 | patent surface 13, element 2 |
| 4 | -103.5371 | 14.4364 | air | patent surface 12 |
| 5 | 21.6675 | 3.4234 | 1.439 / 94.96 | patent surface 11, element 3 |
| 6 | -19.9999 | 0.1 | air | patent surface 10 |
| 7 | infinity | 1 | 1.516 / 64.15 | patent surface 8, diffractive |
| 8 | infinity | 0.1 | air | patent surface 7 |
| 9 | 11.2459 | 4.4558 | 1.439 / 94.96 | patent surface 6, element 4 |
| 10 | -8.9186 | 1.8 | 1.596 / 39.29 | patent surface 5, element 5 |
| 11 | 4.8439 | 3.9495 | 1.617 / 62.8 | patent surface 4, element 6 |
| 12 | -59.4216 | 0.1 | air | patent surface 3 |
| 13 | 3.3609 | 4.1491 | 1.678 / 55.34 | patent surface 2, element 7 |
| 14 | 2.6605 | 0.9145 | air | patent surface 1, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 7 | -0.0006851286 | 1.36333e-05 | -2.05407e-07 | 2.7533e-09 | -5.02831e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0072 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.9145 | mm | 0.045 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints r4 = 4.8439. With r4 = -4.8439 the focal length, the distance to the specimen
  and the sharpness all fit (rays up to NA 0.75 meet within 0.002 mm); with the plus sign the lens
  is 0.23 mm out of focus and blurred. The minus sign was lost.
- The indices are printed with three decimals, so the calculated focus is up to 0.04 mm off.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 between the flat side of the plate and a surface with a very large radius. Here
  they are an ordinary diffractive surface on the flat side; its terms are (index - 1) times the
  shape of the layer.
- Magnification 50 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
