# Fast mirror lens F/1.2, 100 mm, example 2

- lens: US4398809A/example-2
- source: US4398809A
- example: Example 2, in text.md
- type: telescope, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.834
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast mirror lens for image intensifier tubes (night vision), from the patent "High speed
catadioptric system". The light goes through a front lens to a ring mirror on the back of a thick
lens, back to a mirror in the middle of the front lens and through the hole of the ring mirror,
where the correcting lenses are cemented.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 252.742 | 6 | 1.54814 / 45.8 |  |
| 2 | sphere | -3615.329 | 43 | air |  |
| 3 | sphere | -140.131 | 8 | 1.54814 / 45.8 |  |
| 4 | sphere | -222.158 | -8 | mirror | ring mirror M1, back of the glass |
| 5 | sphere | -140.131 | -43 | air | surface 3 again |
| 6 | sphere | -3615.329 | 38 | mirror | mirror M2, on surface 2 |
| 7 | sphere | 40.895 | 5 | 1.4645 / 67.3 | cemented to the hole of M1 |
| 8 | sphere | -140.131 | 8 | 1.54814 / 45.8 | surface 3 again |
| 9 | sphere | -222.158 | 2 | 1.59551 / 39.2 | surface 4 again |
| 10 | sphere | -513.875 | 9.855 | air |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.834 | mm | 0.399 | printed | table header |
| bf | back focal distance |  | 9.855 | mm | 0.0394 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the main mirror lens three times. The rows of its surfaces are repeated for each
  pass.
- Misprint: the patent prints 1.48450 for the index of lens L2 (Abbe number 67.3). Example 1 has
  1.46450 with the same Abbe number, and only with it the printed focal length and back focal
  distance follow. 1.46450 is used.
- The path difference on the axis at F/1.2 is below 0.2 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
