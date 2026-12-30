# Head-mounted display eyepiece, half mirror at 40.5 degrees, 40.7 mm

- lens: US5539578A/example-6
- source: US5539578A
- example: Example 6 in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.69
- wavelength_um: 0.5876
- reading: AI

## Description

Optics for a display worn on the head, by Olympus. A prism with a half mirror inside and a concave
mirror as its back. The focal length is 40.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.2 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 16.2 | 1.51633 / 64.1 |  |
| 3 | sphere | infinity | 13.33917 | 1.51633 / 64.1 | half mirror, reflects here, drawn straight |
| 4 | sphere | -123.40676 | -24.5 | mirror | mirror |
| 5 | sphere | infinity | -24.846988 | air | to the display |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 24.846988 | mm | 0.37 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The path is drawn straight at the half mirror.
  Its angle (between its normal and the axis of the display) is 40.5 degrees; a flat mirror does not
  change the image on the axis.
- The display stands +0.31 mm from the paraxial focus (24.54 mm behind the last surface). The lens
  "Prior art 2" of the same patent, which has nearly the same powers, has nearly the same shift, so
  it is meant.
- The patent tilts the half mirror by less than 45 degrees, so that the display stays clear of the
  head. That is its invention; the lens "Prior art 2" is the same thing at 45 degrees.
- Focal length and field are not printed; the focal length is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
