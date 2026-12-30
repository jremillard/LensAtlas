# Microscope objective 100 times, NA 0.9, with 1 diffractive surface, all of fused silica

- lens: US5631779A/embodiment-9
- source: US5631779A
- example: Embodiment 9 in text.md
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
| 1 | 13.1893 | 4.102532 | 1.49968 | patent surface 27, element 1 |
| 2 | 13.6864 | 29.834 | air | patent surface 26 |
| 3 | -7.7408 | 4.9548 | 1.49968 | patent surface 25, element 2 |
| 4 | -253.5226 | 8.1241 | air | patent surface 24 |
| 5 | -8.7006 | 2.4919 | 1.49968 | patent surface 23, element 3 |
| 6 | 17.0797 | 2.7494 | air | patent surface 22 |
| 7 | -71.347 | 3.7221 | 1.49968 | patent surface 21, element 4 |
| 8 | -16.7564 | 0.15 | air | patent surface 20 |
| 9 | -344.2078 | 4.0673 | 1.49968 | patent surface 19, element 5 |
| 10 | -17.4537 | 0.15 | air | patent surface 18 |
| 11 | 22.5842 | 4.1096 | 1.49968 | patent surface 17, element 6 |
| 12 | -168.5767 | 0.8542 | air | patent surface 16 |
| 13 | 16.1963 | 2.8083 | 1.49968 | patent surface 15, element 7 |
| 14 | 10.4558 | 6.6174 | air | patent surface 14 |
| 15 | -27.2764 | 2 | 1.49968 | patent surface 13, element 8 |
| 16 | 106.5697 | 1.2232 | air | patent surface 12 |
| 17 | 27.4833 | 6.9009 | 1.49968 | patent surface 11, element 9 |
| 18 | -24.4149 | 1.4144 | air | patent surface 10 |
| 19 | infinity | 1 | 1.49968 | patent surface 8, diffractive |
| 20 | infinity | 0.15 | air | patent surface 7 |
| 21 | 24.6366 | 3.6041 | 1.49968 | patent surface 6, element 10 |
| 22 | 24.835 | 0.15 | air | patent surface 5 |
| 23 | 8.2848 | 3.8504 | 1.49968 | patent surface 4, element 11 |
| 24 | 11.927 | 0.1573 | air | patent surface 3 |
| 25 | 4.3657 | 5.3204 | 1.49968 | patent surface 2, element 12 |
| 26 | 4.8102 | 0.8755 | air | patent surface 1, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 19 | -0.0102758 | -1.36158e-06 | -3.77494e-11 | -3.69325e-11 | 3.23198e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0072 | printed | Embodiment 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.8755 | mm | 0.045 | printed | Embodiment 9 in text.md |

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
