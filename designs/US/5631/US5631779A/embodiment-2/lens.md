# Microscope objective 20 times, NA 0.6, with 1 diffractive surface, water immersion

- lens: US5631779A/embodiment-2
- source: US5631779A
- example: Embodiment 2 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus with a fine diffractive surface on a flat plate. The grooves help
to correct the colors. It is for a specimen in water under a cover glass. It magnifies 20 times and
has a numerical aperture of 0.6. It is drawn from the tube to the specimen.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.8.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.0681 | 1.5 | 1.487 / 70.21 | patent surface 23, element 1 |
| 2 | 31.105 | 2.9486 | 1.762 / 40.1 | patent surface 22, element 2 |
| 3 | -23.9945 | 14.1927 | air | patent surface 21 |
| 4 | infinity | 2 | 1.516 / 64.15 | patent surface 20 |
| 5 | infinity | 0.15 | air | patent surface 19, diffractive |
| 6 | 76.0706 | 3.6322 | 1.487 / 70.21 | patent surface 17, element 3 |
| 7 | -11.9017 | 1.5 | 1.603 / 42.32 | patent surface 16, element 4 |
| 8 | -19.2027 | 0.15 | air | patent surface 15 |
| 9 | 41.0966 | 1.5 | 1.749 / 34.96 | patent surface 14, element 5 |
| 10 | 9.6113 | 3.5924 | 1.487 / 70.21 | patent surface 13, element 6 |
| 11 | -58.3918 | 0.15 | air | patent surface 12 |
| 12 | 7.8096 | 3.7076 | 1.487 / 70.21 | patent surface 11, element 7 |
| 13 | -61.176 | 1.5 | 1.639 / 34.48 | patent surface 10, element 8 |
| 14 | 8.6681 | 0.15 | air | patent surface 9 |
| 15 | 6.781 | 2.2181 | 1.487 / 70.21 | patent surface 8, element 9 |
| 16 | 19.8772 | 0.15 | air | patent surface 7 |
| 17 | 5.4626 | 2.2154 | 1.755 / 27.51 | patent surface 6, element 10 |
| 18 | 96.9912 | 1.5 | 1.744 / 44.79 | patent surface 5, element 11 |
| 19 | 3.8226 | 1.3056 | air | patent surface 4 |
| 20 | infinity | 1 | 1.516 / 64.15 | patent surface 3 |
| 21 | infinity | 0.12 | 1.33304 / 55.8 | patent surface 2, water |
| 22 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1, cover glass |
| 23 | infinity | 0 | air | patent surface 0, back of the cover glass, specimen, to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -0.0006243007 | 2.63441e-06 | -9.64788e-09 | -3.15285e-11 | -2.99622e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.0632 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface has a minus sign in the patent (r18 = -800896 in front of the flat side).
  With it the picture lies 0.3 mm behind the specimen and is not sharp (f 9.31); with the other
  direction of the layer all rays up to NA 0.6 meet within 0.001 mm and f is 9.05. So the grooves
  collect the light, as in the other embodiments, and all terms have the opposite sign here.
- The indices are printed with three decimals, so the calculated focus is up to 0.04 mm off.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 1001 between the flat side of the plate and a surface with a very large radius. Here
  they are an ordinary diffractive surface on the flat side; its terms are (index - 1) times the
  shape of the layer.
- Magnification 20 times with a tube lens of about 180 mm. Parfocal length 45 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
