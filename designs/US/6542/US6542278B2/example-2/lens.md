# Laser scanning lens, 3 elements, 344.2 mm

- lens: US6542278B2/example-2
- source: US6542278B2
- example: Numerical Example 2, Table 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 344.2
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of three lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index and Abbe number are at the d line (587.6 nm). The laser has another wavelength.
- The radius across the scan line changes along it: r'(Y) = r (1 + D2 Y² + D4 Y⁴ + D6 Y⁶ + D8 Y⁸ +
  D10 Y¹⁰), with r the printed radius. It is measured in the plane parallel to the axis.

## System

- Object at infinity.
- Stop: 25 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -356 | 4 | 1.78472/25.68 |  |
| 2 | sphere | infinity | 41.5 | air |  |
| 3 | sphere | infinity | 15 | 1.70154/41.24 |  |
| 4 | sphere | -152.57 | 299.4 | air |  |
| 5 | toroid | y: -1000, x: 114.115 | 4 | 1.53041/55.5 |  |
| 6 | toroid | y: -1000, x: -108.212 | 167.6 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

Change of the radius across the scan line:

| surface | D2 |
|---|---|
| 5 | 6.6345E-06 |
| 6 | 8.0461E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) | at 655 nm, the wavelength of the laser | 344.2 | mm | 2.5 | printed | phi_mf = 2.9052E-03 in the table of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- With the indices of the d line, as printed, the focal length is 342.2 mm. At 655 nm the glasses
  have a lower index, about 1.7774, 1.6975 and 1.5279, and it is 343.7 mm.
- The light passes surfaces 1 to 4 twice in this scanner: first on its way to the turning mirror, as
  a slightly spreading beam, then again after the mirror. The table shows the second pass.
- The light at the turning mirror still spreads a little, as from a point about 1.6 m in front of
  surface 1: then the focus along the scan line falls on the drum at the printed distance. For
  parallel light it would lie 88 mm in front of the drum. The patent does not print this distance.
- The spot moves evenly: 46.8, 93.7 and 140.6 mm on the drum at 6.67, 13.33 and 20 degrees.
- Across the scan line the turning mirror is imaged 28 mm in front of the drum with a magnification
  of -0.49.
- The table was read by an AI from the text of the patent and traced before it was taken.
