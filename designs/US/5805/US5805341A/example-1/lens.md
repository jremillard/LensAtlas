# Head-mounted display with a half mirror and a concave mirror, 25 mm, example 1

- lens: US5805341A/example-1
- source: US5805341A
- example: Example 1 in text.md
- type: head-mounted display
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A display that is worn on the head, by Olympus. The light of a small screen passes a half mirror,
comes back from a concave mirror, and the half mirror sends it into the eye. The two eyes see two
displays through lenses whose curved pictures fit together where they overlap. The lens is traced
backwards, as in the patent: from the pupil of the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm). The patent prints no Abbe numbers.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31 | air | pupil of the eye |
| 2 | sphere | infinity | -11 | mirror | half mirror, tilted by 45° in the patent, drawn unfolded |
| 3 | sphere | 50 | 24.266 | mirror | concave mirror |
| 4 | sphere | infinity |  |  | image |

Materials are the refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, absolute value |  | 25 | mm | 0.01 | printed | f of the example, text.md |
| petzval_times_f | Petzval sum (surface curvature times index change, divided by both indices) times focal length | absolute value | 1 |  | 0.002 | printed | PS.f of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half mirror stands at 45°. Because it is flat, it only bends the axis; here the axis is drawn
  straight, so the half mirror is a flat mirror at a right angle to it.
- The patent gives the distance of the picture as 500 mm. With the printed distance of the display
  it is about 870 mm in front of the pupil, which is also the printed radius R of the picture
  (872.896 mm). The thicknesses are kept as printed; the last one leads to the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
