# Eyepiece of a head-mounted display with two half mirrors, 40 mm, field 40 degrees

- lens: US5654828A/example-9
- source: US5654828A
- example: Example 9 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a head-mounted display by Olympus, also usable as a camera lens. Light is folded
twice between a flat and a concave half mirror, which bend it without color errors, and one or two
lenses help. The full field is 40 degrees with a pupil of 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 46.525 | air | stop, pupil of the eye |
| 2 | sphere | 77.5886 | 5.892 | 1.755 / 27.6 | element 1 |
| 3 | sphere | infinity | 2 | 1.755 / 27.6 | element 2 |
| 4 | sphere | infinity | 3.04 | air |  |
| 5 | sphere | -113.54 | -3.04 | mirror | half mirror (concave), reflects here |
| 6 | sphere | infinity | 3.04 | mirror | half mirror (flat), reflects here; the same face as surface 4 |
| 7 | sphere | -113.54 | 2 | 1.487 / 70.4 | half mirror (concave), light passes; the same face as surface 5, element 3 |
| 8 | sphere | -113.54 | 2.5 | 1.5136 / 61.8 | element 4 |
| 9 | sphere | -148.9844 | 28.012 | air | to the image |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 28.012 | mm | 0.3 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the eye through the flat half mirror to the concave one, back to the flat one,
  and then through the concave one to the picture. Each passage of a half mirror has its own row.
- The table was read by an AI from the text of the patent and traced before it was taken.
