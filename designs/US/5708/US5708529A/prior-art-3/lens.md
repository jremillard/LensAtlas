# Headset display with a prism and a concave mirror, 44 x 33.2 degrees, older form

- lens: US5708529A/prior-art-3
- source: US5708529A
- example: Prior art 3, in text.md
- type: headset eyepiece
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 22.0
- wavelength_um: 0.5876
- reading: AI

## Description

The optics for one eye of a headset, by Olympus. Light from a small liquid crystal screen goes
through a half mirror to a concave mirror, comes back and is turned into the eye by the half mirror.
This one has a glass prism with a curved face, two extra lenses and a half mirror. It is the older
form that the patent compares with, with the half mirror at 45 degrees. From the patent
"Head-mounted image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The table runs from the eye to the screen, as printed.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Half field: 22 degrees.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.34 | air | stop, pupil of the eye |
| 2 | sphere | 91.35114 | 33 | 1.516330 / 64.1 |  |
| 3 | sphere | -50.81031 | 0.5 | air |  |
| 4 | sphere | -140.90134 | 1.5 | 1.805177 / 25.4 |  |
| 5 | sphere | -9305.57882 | 2.6 | 1.516330 / 64.1 |  |
| 6 | sphere | -151.92998 | -2.6 | mirror |  |
| 7 | sphere | -9305.57882 | -1.5 | 1.805177 / 25.4 |  |
| 8 | sphere | -140.90134 | -0.5 | air |  |
| 9 | sphere | -50.81031 | -29 | 1.516330 / 64.1 |  |
| 10 | even asphere | infinity | -5.550034 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 10 | 0 | -2.52379E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height of the chief ray on the screen | field 22 degrees | 13 | mm | 0.35 | printed | text: screen of 26.0 x 19.1 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half mirror is left out here and the light path is drawn straight. In the patent it is a plane
  16 mm behind surface 2, and its normal is turned by 45 degrees from the axis of the screen. It
  only folds the path. Radii and thicknesses have the signs for the straight path.
- The field is given as width and height. The half width is used.
- The screen does not stand exactly at the paraxial focus. The printed distance is a balance for the
  whole field, and the picture appears at about one meter instead of far away.
- The last surface is a plane with an aspheric term. Its conic constant of -1 has no effect.
- The table was read by an AI from the text of the patent and traced before it was taken.
