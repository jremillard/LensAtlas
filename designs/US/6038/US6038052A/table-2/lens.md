# Document scanner lens with a mirror on the back of its second lens, 22.4 mm, magnification -0.9

- lens: US6038052A/table-2
- source: US6038052A
- example: Table 2 in text.md
- type: document scanner lens
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.4
- f_number: 4.26
- magnification: -0.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Eastman Kodak for a flat document scanner. The light passes two lenses, turns back at a
mirror and passes the same two lenses again, so a very short lens images the page onto a line sensor
beside it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 43.9605 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.06499 | 3.123 | 1.53172 / 48.76 | element 1 |
| 2 | sphere | -50.04128 | 0.3793 | air |  |
| 3 | sphere | -12.45649 | 0.75 | 1.64769 / 33.85 | element 2 |
| 4 | sphere | -105.641 | -0.75 | mirror | stop |
| 5 | sphere | -12.45649 | -0.3793 | air |  |
| 6 | sphere | -50.04128 | -3.123 | 1.53172 / 48.76 | element 1, on the way back |
| 7 | sphere | 11.06499 | -37.44111 | air |  |
| 8 | sphere | infinity | -0.7 | 1.5249 / 59.8 | cover glass of the sensor |
| 9 | sphere | infinity | -1.09 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | magnification |  | -0.9 |  | 0.005 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed radii of surfaces 5 and 7 (12.45649 and -11.06499) have the wrong sign: light meets
  the same two surfaces again on the way back, so they are -12.45649 and 11.06499 as before the
  mirror. In table 1 the patent keeps the signs.
- The glass of element 1 is printed as LLF6 at first and as LF6 on the way back, both with 1.53172 /
  48.76.
- The table was read by an AI from the text of the patent and traced before it was taken.
