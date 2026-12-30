# Single camera lens with a diffractive face, 35 mm, f/11

- lens: US5543966A/table-1
- source: US5543966A
- example: Table 1
- type: camera lens
- elements: 1
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 11
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

One plastic meniscus with fine rings on its back. The rings bend red light more than blue light,
opposite to the plastic, so that a single lens has corrected colors. It is made for a simple camera
with a bent film. By Eastman Kodak, from the patent "Hybrid refractive/diffractive achromatic camera
lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.42 | 1.4 | 1.492 / 57.3 | plexiglass |
| 2 | 11.4343 | 4.309 | air | diffractive |
| 3 | infinity | 28.3096 | air | stop |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.372872048325E-03 | 8.2643804793E-05 | -1.0411678728E-05 | 6.127467192E-07 | -1.3559693895E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | text before Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent as a cylinder with the radius -120 mm, hollow towards the lens.
- The patent writes the rings as a thin layer with the index 10000 between surface 2, the base, and
  an asphere. The focal length of the layer is printed as 364.2 mm, which gives C2 = -1/(2 x 364.2).
  The other terms are 9999 times the printed AD, AE, AF and AG. The text prints them as "0.8265207E
  8" and so on: the minus sign of the power of ten is lost, it is E-08, E-08, E-10 and E-11.
- Sign of the terms: with the one used here, the light on the axis is the sharpest and its best
  focus, 28.35, is at the printed film distance of 28.31.
- Three later patents, US5581405A, US5589983A and US5638212A, print the same lens. Table 2, a lens
  of f/9, is left out: with its aspheric terms the light does not come together away from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
