# Two-element laser scanning lens with toric and aspheric faces, f 100 mm

- lens: US5343325A/embodiment-1
- source: US5343325A
- example: First embodiment
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 50
- half_field_deg: 45.2
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Photo Optical. A positive lens with strong curves
across the scan line is followed by a negative lens with one aspheric face. The lens is short: the
distance to the paper is less than the focal length. It images the mirror facet onto the paper
across the scan line, so that a tilted facet does no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  second radius is measured in the plane that contains the normal of the curve along the scan line.
  The other surfaces are turned about the axis.

## System

- Object at infinity.
- Stop: 27.76 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -48.152 | 13.91 | 1.71222 | element 1 |
| 2 | toroid | y: -60.11, x: -14.896 | 12.22 | air |  |
| 3 | sphere | -49.0580847724 | 3.76 | 1.48471 | element 2, asphere |
| 4 | sphere | -62.161 | 84.65 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.0329 | 3.2846E-07 | -2.9239E-10 | 7.6774E-14 | 1.502E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.2 | printed | table of embodiment 1 |
| fx | focal length across the scan line (x) |  | 27.19 | mm | 0.06 | printed | fv/f, table of embodiment 1 |
| bf | distance from the last surface to the image | light parallel along the scan line | 84.65 | mm | 0.4 | printed | table of embodiment 1 |
| h | height of the chief ray along the scan line | mirror 27.76 mm in front of surface 1, beam at 45.2 deg | 78.89 | mm | 0.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the formula of the asphere as text. Its k is 1 + K: only then does the
  light stay sharp up to the end of the scan.
- Table 1 does not print the distance from the mirror. 27.76 mm of the second embodiment, which has
  the same first lens, is used: with it the light is sharp across the scan line too.
- Check over the scan up to 45.2 degrees: along the scan line the focus lies between -3.0 and +0.1
  mm from the image plane, across it between -5.7 and +0.1 mm if the line focus stands exactly on
  the mirror. The spot is at 78.86 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
