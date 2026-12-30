# Groove plate with an aspheric front face for a camera rangefinder, f 5.7 mm, F/0.5

- lens: US5877850A/example-7
- source: US5877850A
- example: Example 7 in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.7
- f_number: 0.5
- half_field_deg: 8.0
- wavelength_um: 0.9
- reading: AI

## Description

A plate lens 2.5 mm thick with an aspheric surface on the front and fine grooves on the rear, which
carry all the power. By Olympus: it sends the infrared light of a diode to the subject, so that an
autofocus camera can measure the distance. The grooves (a diffractive surface) replace a thick lens,
and very fast lenses become thin plates.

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

- Object at a distance of 5000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8 degrees.
- Image plane at the printed distance, the last thickness. It is the light-emitting layer inside the
  plastic cover.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.48536 | plate, asphere |
| 2 | infinity | 7.919 | air | diffractive |
| 3 | 2 | 3 | 1.54 | plastic cover of the light source, dome |

Materials are the refractive index at 900 nm. The plates are of acrylic.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.3334E-03 | 3.2738E-06 | -1.1015E-08 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -4.16667E-02 | -5.76139E-04 | 6.19142E-06 | -2.52795E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.05 | printed | Example 7 table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names surface 4 in the table of aspheric terms where its surface 3 is meant: surface 4
  is the plain dome of the light source.
- The patent prints the indices 1553 and 1.48536 of the first two rows exchanged: the plate has the
  thickness, the grooves have none.
- The patent describes the grooves with the ultra-high index method: a layer without thickness and
  with a huge refractive index, bent like an aspheric surface. Here each layer is turned into the
  optical path that the grooves add, (N - 1) times the height of the bent face. The layers are left
  out of the table, so the surfaces have other numbers than in the patent (patent surfaces 1, 2 and
  3, 4 are surfaces 1 to 3 here).
- The tables of the patent print 1553 for the huge index, the text prints 1533. 1533 is right: with
  it the focal length and the place of the light source come out as printed in all 33 examples, and
  the radii are round multiples of 1532. With 1553 all focal lengths are off by up to 1.5 percent.
- The focal lengths (`f`) are doubtful for programs that leave out the grooves: only together with
  the grooves do they come out as printed.
- The source is an infrared light-emitting diode; the patent traces the light from the subject to
  the diode, and so does this table.
- The table was read by an AI from the text of the patent and traced before it was taken.
