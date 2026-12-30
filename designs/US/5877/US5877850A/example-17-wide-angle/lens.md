# Switchable infrared projector for a camera rangefinder, wide-angle position, f 5.7 mm, F/0.6

- lens: US5877850A/example-17-wide-angle
- source: US5877850A
- example: Example 17, wide-angle position in text.md
- type: collimator lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.7
- f_number: 0.6
- half_field_deg: 5.1
- wavelength_um: 0.9
- reading: AI

## Description

Two focal lengths by adding or taking away parts: a positive plate with grooves is added in front of
an ordinary aspheric lens for the wide-angle position. This is the wide-angle position. By Olympus:
it sends the infrared light of a diode to the subject, so that an autofocus camera can measure the
distance. The grooves (a diffractive surface) replace a thick lens, and very fast lenses become thin
plates.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 900 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.9 um, first order. At another wavelength λ the path is φ λ / 0.9 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness. It is the light-emitting layer inside the
  plastic cover.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.48536 | plate 1, diffractive |
| 2 | infinity | 0.725 | air | diffractive |
| 3 | 14.5689 | 6 | 1.48536 | lens 2, asphere |
| 4 | -50.2914 | 3.618 | air | asphere |
| 5 | 2 | 3 | 1.54 | plastic cover of the light source, dome |

Materials are the refractive index at 900 nm. The plates are of acrylic.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.6481E-05 | 4.2726E-07 | 1.1405E-09 |
| 4 | 0 | 4.271E-06 | 1.1812E-06 | -4.522E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -1.1452E-02 | 1.17028E-03 | 7.23058E-06 | -2.02515E-08 |
| 2 | -1.1452E-02 | -1.21489E-03 | 8.97461E-07 | 5.16453E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.05 | printed | Example 17 table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves with the ultra-high index method: a layer without thickness and
  with a huge refractive index, bent like an aspheric surface. Here each layer is turned into the
  optical path that the grooves add, (N - 1) times the height of the bent face. The layers are left
  out of the table, so the surfaces have other numbers than in the patent (patent surfaces 1 and 2,
  3 and 4, 5, 6, 7 are surfaces 1 to 5 here).
- The tables of the patent print 1553 for the huge index, the text prints 1533. 1533 is right: with
  it the focal length and the place of the light source come out as printed in all 33 examples, and
  the radii are round multiples of 1532. With 1553 all focal lengths are off by up to 1.5 percent.
- The focal lengths (`f`) are doubtful for programs that leave out the grooves: only together with
  the grooves do they come out as printed.
- The patent does not give the distance to the subject for this example. The light source as printed
  is in focus for a subject at 3 m, the distance that the patent gives for examples 24 to 29.
- The telephoto position of the same example is in example-17-telephoto.
- The source is an infrared light-emitting diode; the patent traces the light from the subject to
  the diode, and so does this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
