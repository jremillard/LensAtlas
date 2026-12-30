# Eyepiece of a head-mounted display with two half mirrors, 40 mm, field 90 degrees

- lens: US5654828A/example-4
- source: US5654828A
- example: Example 4 in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 4
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a head-mounted display by Olympus, also usable as a camera lens. Light is folded
twice between a flat and a concave half mirror, which bend it without color errors, and one or two
lenses help. The full field is 90 degrees with a pupil of 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13.562 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 2 | 1.755 / 27.6 | element 1 |
| 3 | sphere | infinity | 2.406 | air |  |
| 4 | sphere | -148.2359 | -2.406 | mirror | half mirror (concave), reflects here |
| 5 | sphere | infinity | 2.406 | mirror | half mirror (flat), reflects here; the same face as surface 3 |
| 6 | sphere | -148.2359 | 2 | 1.487 / 70.4 | half mirror (concave), light passes; the same face as surface 4, element 2 |
| 7 | sphere | -148.2359 | 10.071 | air |  |
| 8 | sphere | 57.1763 | 19.262 | 1.755 / 27.6 | element 3 |
| 9 | sphere | -335.3215 | 20.967 | air | to the image |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 20.967 | mm | 0.3 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the eye through the flat half mirror to the concave one, back to the flat one,
  and then through the concave one to the picture. Each passage of a half mirror has its own row.
- The table was read by an AI from the text of the patent and traced before it was taken.
