# Laser scanning lens, 5 elements

- lens: US5148304A/example-4-scan
- source: US5148304A
- example: Example 4, scanning lens, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for the plane of a flat scanner, by Dainippon Screen, made of four lenses near the
turning mirror and one anamorphic lens far away, close to the picture. The last lens is curved along
the scan line too: its two surfaces are nearly concentric, and its power across the scan line falls
towards its ends. That flattens the picture across the scan line. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 25 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -70.851 | 16.074 | 1.82496 |  |
| 2 | sphere | -62.561 | 7.668 | air |  |
| 3 | sphere | -63.596 | 5 | 1.82496 |  |
| 4 | sphere | 978.014 | 15.782 | 1.66964 |  |
| 5 | sphere | -107.673 | 0.5 | air |  |
| 6 | sphere | -1245.193 | 13.019 | 1.82496 |  |
| 7 | sphere | -146.872 | 219.362 | air |  |
| 8 | toroid | y: 444.025, x: infinity | 5 | 1.48577 |  |
| 9 | toroid | y: 439.025, x: -80 | 275.712 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the picture along the scan line | mirror turned so that the beam leaves at 25 deg | 175 | mm | 1.75 | printed | half of the scanning width of 350 mm, Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print the focal length. It is 399.43 mm, calculated.
- The text gives the formula of the anamorphic surface (surface 9) only as a picture. A toroid with
  the two printed radii is taken: near the axis it is the same.
- In this example the light in front of the mirror comes to its focus across the scan line 5.3 mm
  before the mirror, so the image of the mirror itself lies behind the picture.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.23: the
  image lies 287.0 mm behind the lens, the drum 275.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
