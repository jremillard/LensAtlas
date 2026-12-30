# Microscope objective 50 times, NA 0.7, with 2 diffractive surfaces, all of fused silica

- lens: US5631779A/embodiment-6
- source: US5631779A
- example: Embodiment 6 in text.md
- type: microscope objective
- elements: 5
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- wavelength_um: 0.4416
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves
correct the colors without glued lenses or soft crystals, so that all lenses can be made of fused
silica for ultraviolet light. It is made for laser scanning microscopes with violet and ultraviolet
light. It magnifies 50 times and has a numerical aperture of 0.7. It is drawn from the tube to the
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.04.
- Field: image heights up to 0.2.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.6739 | 5 | 1.46622 | patent surface 16, element 1 |
| 2 | -9.3997 | 2.3926 | air | patent surface 15 |
| 3 | infinity | 1 | 1.46622 | patent surface 13, diffractive |
| 4 | infinity | 2.0025 | air | patent surface 12 |
| 5 | -3946.0273 | 2.6929 | 1.46622 | patent surface 11, element 2 |
| 6 | -16.2471 | 0.2 | air | patent surface 10 |
| 7 | infinity | 1 | 1.46622 | patent surface 8, diffractive |
| 8 | infinity | 0.2 | air | patent surface 7 |
| 9 | 16.8378 | 2.7977 | 1.46622 | patent surface 6, element 3 |
| 10 | -65.8028 | 0.2 | air | patent surface 5 |
| 11 | 7.3945 | 2.8804 | 1.46622 | patent surface 4, element 4 |
| 12 | 18.9946 | 0.2 | air | patent surface 3 |
| 13 | 3.0051 | 3.8538 | 1.46622 | patent surface 2, element 5 |
| 14 | 1.9996 | 0.866 | air | patent surface 1, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | 0.01184273 | 9.44679e-05 | -3.72543e-07 | -1.35587e-09 | 6.27142e-10 |
| 7 | -0.01521653 | -3.55512e-05 | 2.5558e-07 | -2.7694e-09 | -4.92542e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0072 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.866 | mm | 0.045 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that this lens is corrected for 441 nm and 325 nm. It is written here for 441.6 nm
  (helium-cadmium laser); there the printed focal length and the distance to the specimen follow.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 (told for the other embodiments; the method fits here) between the flat side of
  the plate and a surface with a very large radius. Here they are an ordinary diffractive surface on
  the flat side; its terms are (index - 1) times the shape of the layer.
- Magnification 50 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
