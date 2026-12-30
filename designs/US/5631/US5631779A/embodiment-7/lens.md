# Microscope objective 100 times, NA 0.9, with 3 diffractive surfaces, all of fused silica

- lens: US5631779A/embodiment-7
- source: US5631779A
- example: Embodiment 7 in text.md
- type: microscope objective
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- wavelength_um: 0.4416
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves
correct the colors without glued lenses or soft crystals, so that all lenses can be made of fused
silica for ultraviolet light. It is made for laser scanning microscopes with violet and ultraviolet
light. It magnifies 100 times and has a numerical aperture of 0.9. It is drawn from the tube to the
specimen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 441.6 nm, calculated for the printed materials.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.4416 um, first order. At another wavelength λ the path is φ λ /
  0.4416 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.24.
- Field: image heights up to 0.1.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.3843 | 5 | 1.46622 | patent surface 25, element 1 |
| 2 | 3.5803 | 3.9752 | air | patent surface 24 |
| 3 | -48.6437 | 3.5626 | 1.46622 | patent surface 23, element 2 |
| 4 | -5.2022 | 0.2 | air | patent surface 22 |
| 5 | infinity | 1 | 1.46622 | patent surface 20, diffractive |
| 6 | infinity | 3.5485 | air | patent surface 19 |
| 7 | -4.9177 | 2.585 | 1.46622 | patent surface 18, element 3 |
| 8 | -8.4376 | 0.2003 | air | patent surface 17 |
| 9 | 10.6927 | 2 | 1.46622 | patent surface 16, element 4 |
| 10 | 6.8166 | 3.619 | air | patent surface 15 |
| 11 | 91.0899 | 2.8321 | 1.46622 | patent surface 14, element 5 |
| 12 | -28.6396 | 0.2 | air | patent surface 13 |
| 13 | infinity | 1 | 1.46622 | patent surface 11, diffractive |
| 14 | infinity | 0.2 | air | patent surface 10 |
| 15 | 16.2334 | 5 | 1.46622 | patent surface 9, element 6 |
| 16 | -15.451 | 0.2 | air | patent surface 8 |
| 17 | infinity | 1 | 1.46622 | patent surface 6, diffractive |
| 18 | infinity | 0.2 | air | patent surface 5 |
| 19 | 7.7297 | 3.6571 | 1.46622 | patent surface 4, element 7 |
| 20 | 25.5673 | 0.2 | air | patent surface 3 |
| 21 | 3.1721 | 3.9565 | 1.46622 | patent surface 2, element 8 |
| 22 | 3.5097 | 0.5202 | air | patent surface 1, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | 0.008542628 | -1.57706e-05 | -4.11489e-06 | 7.648e-08 | -1.18926e-08 |
| 13 | -0.01284555 | 3.15284e-05 | -1.39031e-07 | 1.11483e-08 | -3.24566e-10 |
| 17 | 0.003071064 | -5.86575e-05 | 1.05584e-07 | -1.14914e-08 | 4.38189e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.006 | printed | Embodiment 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.5202 | mm | 0.045 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that this lens is corrected for 441 nm and 325 nm. It is written here for 441.6 nm
  (helium-cadmium laser); there the printed focal length and the distance to the specimen follow.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 (told for the other embodiments; the method fits here) between the flat side of
  the plate and a surface with a very large radius. Here they are an ordinary diffractive surface on
  the flat side; its terms are (index - 1) times the shape of the layer.
- Magnification 100 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
