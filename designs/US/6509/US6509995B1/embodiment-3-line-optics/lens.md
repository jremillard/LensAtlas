# Line-focus optics of a laser scanner with two plastic lenses, made to stay sharp when warm

- lens: US6509995B1/embodiment-3-line-optics
- source: US6509995B1
- example: Specific example of the third embodiment, FIGS. 8A and 8B, in text.md
- type: laser beam shaper
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Three lenses that focus the parallel laser beam to a line on the turning mirror of a laser scanner,
by Ricoh. Two negative plastic lenses share the power that makes good for the warming of the plastic
scanning lenses behind the mirror; a glass lens brings the light to the focus. Along the line the
three lenses have no power together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, the wavelength of the laser, and 25 °C.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -119.52, x: -16.7 | 3 | 1.523978 | plastic, 110 |
| 2 | toroid | y: infinity, x: 16.7 | 5 | air |  |
| 3 | toroid | y: infinity, x: -16.7 | 3 | 1.523978 | plastic, 111 |
| 4 | sphere | infinity | 5 | air |  |
| 5 | toroid | y: infinity, x: 13.54 | 6 | 1.733278 | glass, 112 |
| 6 | sphere | -179.978 | 129.8 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_x | paraxial image across the scan line (x) from the last surface, the turning mirror |  | 129.8 | mm | 0.519 | printed | data of Specific example of the third embodiment, FIGS. 8A and 8B, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the scanning lenses behind the mirror are printed as 225.3 mm along the scan
  line and 78 mm across, without a table.
- The table was read by an AI from the text of the patent and traced before it was taken.
