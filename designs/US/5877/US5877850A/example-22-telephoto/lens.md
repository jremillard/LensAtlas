# Switchable infrared projector for a camera rangefinder, telephoto position, f 11.4 mm, F/0.6

- lens: US5877850A/example-22-telephoto
- source: US5877850A
- example: Example 22, telephoto position in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 0.6
- half_field_deg: 2.0
- wavelength_um: 0.9
- reading: AI

## Description

Two focal lengths by adding or taking away parts: a thicker plate with grooves is added behind an
ordinary aspheric lens for the wide-angle position, and the main lens stays where it is. This is the
telephoto position. By Olympus: it sends the infrared light of a diode to the subject, so that an
autofocus camera can measure the distance. The grooves (a diffractive surface) replace a thick lens,
and very fast lenses become thin plates.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 900 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2 degrees.
- Image plane at the printed distance, the last thickness. It is the light-emitting layer inside the
  plastic cover.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.925 | 6 | 1.48536 | lens, asphere |
| 2 | -46.091 | 16.738 | air | asphere |
| 3 | 2 | 3 | 1.54 | plastic cover of the light source, dome |

Materials are the refractive index at 900 nm. The plates are of acrylic.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.1271E-05 | 2.8387E-07 | 1.1218E-09 |
| 2 | 0 | 1.3446E-05 | 7.9855E-07 | -2.7104E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.05 | printed | Example 22 table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves with the ultra-high index method: a layer without thickness and
  with a huge refractive index, bent like an aspheric surface. Here each layer is turned into the
  optical path that the grooves add, (N - 1) times the height of the bent face. The layers are left
  out of the table, so the surfaces have other numbers than in the patent (patent surfaces 1, 2, 7
  are surfaces 1 to 3 here).
- The tables of the patent print 1553 for the huge index, the text prints 1533. 1533 is right: with
  it the focal length and the place of the light source come out as printed in all 33 examples, and
  the radii are round multiples of 1532. With 1553 all focal lengths are off by up to 1.5 percent.
- The focal lengths (`f`) are doubtful for programs that leave out the grooves: only together with
  the grooves do they come out as printed.
- The wide-angle position of the same example is in example-22-wide-angle.
- The source is an infrared light-emitting diode; the patent traces the light from the subject to
  the diode, and so does this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
