# Microscope objective 100 times, NA 1.1, with 1 diffractive surface, water immersion

- lens: US5631779A/embodiment-1
- source: US5631779A
- example: Embodiment 1 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves help
to correct the colors. It is for a specimen in water under a cover glass. It magnifies 100 times and
has a numerical aperture of 1.1. It is drawn from the tube to the specimen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 587.6 nm, as printed; water 1.33304.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.96.
- Field: image heights up to 0.05.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1268 | 7 | 1.596 / 39.3 | patent surface 22, element 1 |
| 2 | -11.1831 | 2.0598 | 1.678 / 55.34 | patent surface 21, element 2 |
| 3 | 2.9707 | 8.5761 | air | patent surface 20 |
| 4 | -7.3769 | 7 | 1.596 / 39.29 | patent surface 19, element 3 |
| 5 | 14.3804 | 2.2382 | 1.497 / 81.14 | patent surface 18, element 4 |
| 6 | -12.1862 | 0.15 | air | patent surface 17 |
| 7 | 55.2542 | 1 | 1.596 / 39.29 | patent surface 16, element 5 |
| 8 | 5.7355 | 4.2904 | 1.497 / 81.14 | patent surface 15, element 6 |
| 9 | -4.7497 | 1 | 1.678 / 55.34 | patent surface 14, element 7 |
| 10 | -8.6431 | 0.15 | air | patent surface 13 |
| 11 | infinity | 1.5 | 1.516 / 64.14 | patent surface 11, diffractive |
| 12 | infinity | 0.15 | air | patent surface 10 |
| 13 | 9.3735 | 3.3432 | 1.497 / 81.14 | patent surface 9, element 8 |
| 14 | -8.2626 | 1 | 1.678 / 55.34 | patent surface 8, element 9 |
| 15 | 5.6995 | 3.7582 | 1.488 / 70.21 | patent surface 7, element 10 |
| 16 | -7.2872 | 0.15 | air | patent surface 6 |
| 17 | 4.4815 | 2.2727 | 1.678 / 55.34 | patent surface 5, element 11 |
| 18 | 6.6313 | 0.15 | air | patent surface 4 |
| 19 | 2.0016 | 2.5814 | 1.596 / 39.3 | patent surface 3, element 12 |
| 20 | infinity | 0.12 | 1.33304 / 55.8 | patent surface 2, water |
| 21 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1, cover glass |
| 22 | infinity | 0 | air | patent surface 0, back of the cover glass, specimen, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 11 | -0.0009018271 | 2.82845e-05 | -6.95088e-07 | 6.43649e-08 | -3.21846e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a focal length of 3.6 mm. The table gives 1.80, and so does the magnification:
  100 times with the tube length of 180 mm that the other embodiments have. 3.6 belongs to the
  lenses with 50 times.
- The indices are printed with three decimals, so the calculated focus is up to 0.04 mm off.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 10001 between the flat side of the plate and a surface with a very large radius. Here
  they are an ordinary diffractive surface on the flat side; its terms are (index - 1) times the
  shape of the layer.
- Magnification 100 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
