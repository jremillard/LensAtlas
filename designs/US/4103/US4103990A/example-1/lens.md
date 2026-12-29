# Mirror lens for copying at full size, 154 mm, f/4.5

- lens: US4103990A/example-1
- source: US4103990A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 154
- f_number: 4.5
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens for full-size copies by Canon. Two single lenses stand in front of a slightly curved
mirror. The light goes through them, is reflected at the mirror, where the stop is, and goes back
through the same lenses. So the system acts like a symmetric lens of twice as many parts.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 267.16 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 40.857 | 10.34 | 1.60311 / 60.7 | positive lens |
| 2 | sphere | 92.276 | 2.51 | air |  |
| 3 | sphere | 34.968 | 5.31 | 1.80518 / 25.4 | negative lens |
| 4 | sphere | 25.772 | 15.33 | air |  |
| 5 | sphere | -4453.8 | -15.33 | mirror | mirror, stop |
| 6 | sphere | 25.772 | -5.31 | 1.80518 / 25.4 | surface 4 again |
| 7 | sphere | 34.968 | -2.51 | air | negative lens, surface 3 again |
| 8 | sphere | 92.276 | -10.34 | 1.60311 / 60.7 | surface 2 again |
| 9 | sphere | 40.857 | -267.1617 | air | positive lens, surface 1 again |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 154 | mm | 0.616 | printed | table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. The patent only says "uni-magnification", so the object is put where
  the magnification has the size 1. There the image lies in the same plane as the object.
- Stop: not marked. The system is symmetric with the mirror in the middle, so the mirror is taken as
  the stop.
- The light passes the lenses twice, so each of their surfaces has two rows.
- F-number: the printed 4.5 belongs to the focal length, as for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
