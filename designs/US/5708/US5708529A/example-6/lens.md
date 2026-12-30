# Headset display with a prism and a concave mirror, 37 x 27.6 degrees

- lens: US5708529A/example-6
- source: US5708529A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: AI

## Description

The optics for one eye of a headset, by Olympus. Light from a small liquid crystal screen goes
through a half mirror to a concave mirror, comes back and is turned into the eye by the half mirror.
This one has a half mirror inside a glass prism. The half mirror stands steeper than usual, so that
the screen stays away from the forehead. From the patent "Head-mounted image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The table runs from the eye to the screen, as printed.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Half field: 18.5 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.2 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 29.53917 | 1.516330 / 64.1 |  |
| 3 | sphere | -123.40676 | -24.5 | mirror |  |
| 4 | sphere | infinity | -24.846988 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height of the chief ray on the screen | field 18.5 degrees | 13 | mm | 0.1 | printed | text: screen of 26.0 x 19.1 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half mirror is left out here and the light path is drawn straight. In the patent it is a plane
  16.2 mm behind surface 2, and its normal is turned by 40.5 degrees from the axis of the screen. It
  only folds the path. Radii and thicknesses have the signs for the straight path.
- The field is given as width and height. The half width is used.
- The screen does not stand exactly at the paraxial focus. The printed distance is a balance for the
  whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
