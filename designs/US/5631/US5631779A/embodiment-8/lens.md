# Microscope objective 100 times, NA 0.9, with 3 diffractive surfaces, all of fused silica

- lens: US5631779A/embodiment-8
- source: US5631779A
- example: Embodiment 8 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- wavelength_um: 0.266
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves
correct the colors without glued lenses or soft crystals, so that all lenses can be made of fused
silica for ultraviolet light. It works in deep ultraviolet light, at 266 nm. It magnifies 100 times
and has a numerical aperture of 0.9. It is drawn from the tube to the specimen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 266 nm, calculated for the printed materials.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.266 um, first order. At another wavelength λ the path is φ λ / 0.266
  (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.48.
- Field: image heights up to 0.1.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2056 | 7 | 1.49968 | patent surface 31, element 1 |
| 2 | 22.5706 | 25.9711 | air | patent surface 30 |
| 3 | 136.3117 | 6.2379 | 1.49968 | patent surface 29, element 2 |
| 4 | 9.5754 | 6.0496 | air | patent surface 28 |
| 5 | -8.641 | 3.2223 | 1.49968 | patent surface 27, element 3 |
| 6 | 9.6929 | 2.0635 | air | patent surface 26 |
| 7 | -151.2259 | 3.3455 | 1.49968 | patent surface 25, element 4 |
| 8 | -16.4878 | 0.15 | air | patent surface 24 |
| 9 | infinity | 5.9248 | 1.49968 | patent surface 22, element 5, diffractive |
| 10 | -18.8858 | 6.0351 | air | patent surface 21 |
| 11 | 24.0674 | 3.0545 | 1.49968 | patent surface 20, element 6 |
| 12 | -118.9395 | 0.15 | air | patent surface 19 |
| 13 | infinity | 1 | 1.49968 | patent surface 17, diffractive |
| 14 | infinity | 0.15 | air | patent surface 16 |
| 15 | 14.772 | 2 | 1.49968 | patent surface 15, element 7 |
| 16 | 9.5514 | 4.6278 | air | patent surface 14 |
| 17 | -31.2416 | 2 | 1.49968 | patent surface 13, element 8 |
| 18 | 684.8949 | 0.4264 | air | patent surface 12 |
| 19 | 70.668 | 6.8566 | 1.49968 | patent surface 11, element 9 |
| 20 | -18.615 | 2.338 | air | patent surface 10 |
| 21 | infinity | 1 | 1.49968 | patent surface 8, diffractive |
| 22 | infinity | 0.15 | air | patent surface 7 |
| 23 | 18.3477 | 2.829 | 1.49968 | patent surface 6, element 10 |
| 24 | 42.4203 | 0.15 | air | patent surface 5 |
| 25 | 8.6006 | 3.4758 | 1.49968 | patent surface 4, element 11 |
| 26 | 18.1769 | 0.15 | air | patent surface 3 |
| 27 | 3.5905 | 4.2051 | 1.49968 | patent surface 2, element 12 |
| 28 | 4.5891 | 0.8232 | air | patent surface 1, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | -0.001388542 | 2.32811e-05 | 7.42643e-08 | -3.09069e-10 | 7.31189e-11 |
| 13 | 0.000216048 | 4.05846e-06 | 1.25266e-07 | 1.61396e-09 | -1.42574e-12 |
| 21 | -0.01075269 | -9.78136e-06 | -5.52784e-08 | -1.51562e-09 | 1.42616e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0072 | printed | Embodiment 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.8232 | mm | 0.045 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the wavelength of this embodiment. With fused silica at 266 nm the focal
  length and the distance to the specimen follow to 4 digits; at 248 nm and at 257 nm they do not.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 (told for the other embodiments; the method fits here) between the flat side of
  the plate and a surface with a very large radius. Here they are an ordinary diffractive surface on
  the flat side; its terms are (index - 1) times the shape of the layer.
- Magnification 100 times with a tube lens of about 360 mm. Parfocal length 100 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
