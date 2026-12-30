# Beam optics of a laser scanner, from the diode to the turning mirror, example 1

- lens: US6417509B1/example-1-beam-optics
- source: US6417509B1
- example: First Example, light source to turning mirror, in text.md
- type: laser beam shaper
- elements: 4
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.655
- reading: AI

## Description

The optics between the laser diode and the turning mirror of a laser scanner, by Ricoh. A coupling
lens of three glasses makes the light parallel and a cylinder lens focuses it to a line on the
turning mirror. The table runs from the diode to the turning mirror (polygon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- The patent does not print the wavelength of the index. The indices are those at 655 nm, the
  wavelength of the related patent US6509995B1.

## System

- Object at a distance of 1 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3 | 1.514 | cover glass of the laser diode |
| 2 | sphere | infinity | 8.593 | air |  |
| 3 | sphere | -23.171 | 2.6 | 1.6421185 |  |
| 4 | sphere | -8.95 | 20 | air |  |
| 5 | sphere | 202.153 | 2 | 1.8274625 |  |
| 6 | sphere | 20.821 | 5 | 1.720853 |  |
| 7 | sphere | -35.406 | 173.473 | air |  |
| 8 | toroid | y: infinity, x: 54.9 | 3 | 1.5143315 |  |
| 9 | sphere | infinity | 104.64 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_x | paraxial image across the scan line (x) from the last surface: the line focus on the turning mirror |  | 104.64 | mm | 0.5 | printed | data of First Example, light source to turning mirror, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the laser diode has a cover glass of 0.3 mm with an index of 1.514, but its
  table does not have it. It is put in here as surfaces 1 and 2, 1 mm from the diode, a chosen place
  that does not matter; the distance from the diode to the first lens stays 9.893 mm. With the glass
  the line focus falls on the turning mirror to 0.1 mm and the light along the scan line is exactly
  parallel, in all four examples; without it neither is true.
- Paraxial: across the scan line the focus lies 104.8 mm behind the last surface, along the scan
  line the light is nearly parallel (focus more than 6 km away).
- The second, third and fourth examples have the same coupling lens, 10.784 mm from the diode, and
  other lenses behind it. Second: 150.473 mm behind it a cylinder lens with -200.000 along the scan
  line, 3.000 mm thick, 20.000 mm further one with 77.4 across it, 3.000 mm thick. Third: 173.473 mm
  behind it one lens with -200.000 along and 77.5 across, 3.000 mm thick. Fourth: the same with
  aspheric terms, in text.md. All have the index 1.5143315 and stand 104.640 mm from the turning
  mirror. They were traced too: with the cover glass the focus lies on the mirror to 0.1 mm in all.
- The table was read by an AI from the text of the patent and traced before it was taken.
