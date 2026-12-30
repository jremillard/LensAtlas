# Zoom of two groove plates for a camera rangefinder, f 12 to 24 mm, F/1.2

- lens: US5877850A/example-25
- source: US5877850A
- example: Example 25 in text.md
- type: collimator lens
- elements: 2
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- f_number: 1.2
- wavelength_um: 0.9
- reading: AI

## Description

Two positive plates with grooves only on their rear faces. By Olympus: it sends the infrared light
of a diode to the subject, so that an autofocus camera can measure the distance. The grooves (a
diffractive surface) replace a thick lens, and very fast lenses become thin plates.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 900 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.9 um, first order. At another wavelength λ the path is φ λ / 0.9 (λ in um).
  A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness. It is the light-emitting layer inside the
  plastic cover.

| position | focal length | half field (deg) | object distance | D1 | D2 |
|---|---|---|---|---|---|
| 1 | 12 | 0.95 | 3000 | 3.908 | 9.169 |
| 2 | 24 | 0.48 | 5000 | 23.908 | 2.036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.48536 | plate 1 |
| 2 | infinity | D1 | air | diffractive |
| 3 | infinity | 2 | 1.48536 | plate 2 |
| 4 | infinity | D2 | air | diffractive |
| 5 | infinity | 1 | 1.54 | plastic cover of the light source |

Materials are the refractive index at 900 nm. The plates are of acrylic.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -1.76775E-02 | 5.55794E-06 | -3.46676E-09 | 3.59193E-12 |
| 4 | -2.94627E-02 | 1.15136E-04 | -4.32928E-07 | -2.44584E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.1 | printed | Example 25 table in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.1 | printed | Example 25 table in text.md |
| f_group1 | focal length of plate 1 |  | 28.289 | mm | 0.042 | printed | Table of the values of phi_1, phi_2 and alpha in text.md |
| f_group2 | focal length of plate 2 |  | 16.969 | mm | 0.025 | printed | Table of the values of phi_1, phi_2 and alpha in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves with the ultra-high index method: a layer without thickness and
  with a huge refractive index, bent like an aspheric surface. Here each layer is turned into the
  optical path that the grooves add, (N - 1) times the height of the bent face. The layers are left
  out of the table, so the surfaces have other numbers than in the patent (patent surfaces 1, 2 and
  3, 4, 5 and 6, 7 are surfaces 1 to 5 here).
- The tables of the patent print 1553 for the huge index, the text prints 1533. 1533 is right: with
  it the focal length and the place of the light source come out as printed in all 33 examples, and
  the radii are round multiples of 1532. With 1553 all focal lengths are off by up to 1.5 percent.
- The focal lengths (`f_1`, `f_2`, `f_group1`, `f_group2`) are doubtful for programs that leave out
  the grooves: only together with the grooves do they come out as printed.
- The source is an infrared light-emitting diode; the patent traces the light from the subject to
  the diode, and so does this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
