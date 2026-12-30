# Eyepiece of a head-mounted display with two half mirrors, 40 mm, field 120 degrees

- lens: US5654828A/example-5
- source: US5654828A
- example: Example 5 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a head-mounted display by Olympus, also usable as a camera lens. Light is folded
twice between a flat and a concave half mirror, which bend it without color errors, and one or two
lenses help. The full field is 120 degrees with a pupil of 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13.075 | air | stop, pupil of the eye |
| 2 | sphere | -1753.486 | 16.015 | 1.487 / 70.3 | element 1 |
| 3 | sphere | -48.2219 | 0.1 | air |  |
| 4 | sphere | infinity | 2 | 1.755 / 27.6 | element 2 |
| 5 | sphere | infinity | 5.811 | air |  |
| 6 | sphere | -168.8179 | -5.811 | mirror | half mirror (concave), reflects here |
| 7 | sphere | infinity | 5.811 | mirror | half mirror (flat), reflects here; the same face as surface 5 |
| 8 | sphere | -168.8179 | 2 | 1.6437 / 45.5 | half mirror (concave), light passes; the same face as surface 6, element 3 |
| 9 | sphere | -168.8179 | 3.883 | air |  |
| 10 | sphere | 118.0595 | 15.943 | 1.6758 / 31.7 | element 4 |
| 11 | sphere | -297.7776 | 14.287 | air | to the image |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 14.287 | mm | 0.3 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the eye through the flat half mirror to the concave one, back to the flat one,
  and then through the concave one to the picture. Each passage of a half mirror has its own row.
- The text prints F/4 for this example. A focal length of 40 mm and a pupil of 6 mm give F/6.7,
  which is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
