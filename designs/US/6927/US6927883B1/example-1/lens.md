# Laser scanning lens, 3 elements, 343 mm

- lens: US6927883B1/example-1
- source: US6927883B1
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 343
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a fast laser printer, by Canon, for a mirror wheel that is smaller than the
beam. A spherical lens and a cylinder lens near the wheel focus the beam along the scan line; they
are easy to make of glass. A long lens near the middle of the path images the facets onto the drum.
The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 655 nm.
- The radius across the scan line changes along it: r_x(y) = r_x (1 + D2 y²).

## System

- Object at infinity.
- Stop: 25 in front of surface 1.
- F-number 40 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -263.3 | 4 | 1.51389 | element 1 |
| 2 | sphere | 2098.45606 | 41.45 | air |  |
| 3 | sphere | infinity | 15 | 1.6667 | element 2 |
| 4 | toroid | y: -145.5, x: infinity | 214 | air |  |
| 5 | toroid | y: -1000, x: 114.1 | 4 | 1.525 | element 3, index calculated |
| 6 | toroid | y: -1000, x: -109.8 | 168 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

Change of the radius across the scan line:

| surface | D2 |
|---|---|
| 5 | 6.634E-06 |
| 6 | 7.914E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 343 | mm | 1.37 | printed | data of Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is told in words, "about 40", for the light that reaches the drum.
- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Check with real rays: the beam lands at 48.1, 96.4, 145.0 mm for 8, 16 and 24 degrees; the focus
  stays within 1.3 mm along the scan line and 0.8 mm across it.
- The index of the long lens (element 3) is not printed. 1.525 is calculated: with it the line of
  light on the turning mirror is imaged exactly onto the drum.
- The light meets the turning mirror 0.8 degrees out of the plane of the scan. That is left out
  here.
- Example 4 has the same numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
