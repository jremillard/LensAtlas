# Laser scanning lens, 2 elements, 200 mm, f/100

- lens: US4818046A/embodiment-2
- source: US4818046A
- example: Embodiment 2, Table 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 100
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Kyocera, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive indices are as printed, taken to be those at 780 nm.

## System

- Object at infinity.
- Stop: 24 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 24 | 1.45305 |  |
| 2 | toroid | y: 327.358, x: infinity | 16 | air |  |
| 3 | toroid | y: infinity, x: -100 | 25 | 1.8842 |  |
| 4 | toroid | y: -144.114, x: -36.22 | 208.1019 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | data of Embodiment 2, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
