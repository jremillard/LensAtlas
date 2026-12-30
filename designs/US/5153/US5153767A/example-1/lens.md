# Laser scanning lens, 2 elements, 168.3 mm, f/26.6

- lens: US5153767A/example-1
- source: US5153767A
- example: Numerical example 1, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 168.3
- f_number: 26.6
- half_field_deg: 36.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 32.7 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -100.8 | 11.4 | 1.51315 |  |
| 2 | sphere | -81.7 | 22.9 | air |  |
| 3 | toroid | y: infinity, x: -88.9 | 16.7 | 1.59922 |  |
| 4 | toroid | y: -131.6, x: -25.8 | 166.7252 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 168.3 | mm | 0.673 | printed | data of Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The F-number is that along the scan. Across it the patent prints 38.1.
- Check of the scan: at 12.2, 24.4 and 36.6 degrees the beam lands at 35.9, 71.9 and 108.1 mm; the
  focal length times the angle gives 35.8, 71.7 and 107.5 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.27: the
  image lies 172.3 mm behind the lens, the drum 166.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
